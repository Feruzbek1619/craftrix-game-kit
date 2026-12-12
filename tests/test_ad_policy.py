import importlib.util
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("ad", ROOT / "skills/fair-monetization/scripts/ad_policy_check.py")
ad = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = ad
spec.loader.exec_module(ad)


def codes(findings):
    return {f.code for f in findings}


class ConfigTest(unittest.TestCase):
    def test_defaults_pass_levels_profile(self):
        self.assertEqual(ad.check_config({}), [])

    def test_aggressive_interstitial_fails(self):
        found = codes(ad.check_config({"interstitial": {"start_level": 1, "min_interval_s": 30,
                                                        "after_loss": True, "at_launch": True}}))
        self.assertTrue({"inter-start", "inter-interval", "inter-after-loss", "inter-at-launch"} <= found)

    def test_kids_profile_is_stricter(self):
        found = codes(ad.check_config({"profile": "kids", "personalized": True}))
        self.assertTrue({"inter-start", "inter-frequency", "inter-interval", "app-open-kids", "kids-personalized"} <= found)

    def test_kids_profile_valid_config(self):
        cfg = {"profile": "kids", "interstitial": {"start_level": 15, "every_n_wins": 3, "min_interval_s": 180},
               "app_open": {"enabled": False}}
        self.assertEqual(ad.check_config(cfg), [])

    def test_app_profile_needs_first_day_free(self):
        self.assertIn("inter-grace", codes(ad.check_config({"profile": "app", "interstitial": {"min_interval_s": 120}})))

    def test_required_rewarded_and_covering_banner(self):
        found = codes(ad.check_config({"rewarded": {"required": True}, "banner": {"covers_gameplay": True}}))
        self.assertEqual(found, {"rewarded-required", "banner-covers"})

    def test_unknown_profile(self):
        self.assertEqual(codes(ad.check_config({"profile": "casino"})), {"profile"})


class LogTest(unittest.TestCase):
    def wins(self, start_t, start_level, n, step=60):
        return [{"t": start_t + i * step, "type": "level_win", "level": start_level + i} for i in range(n)]

    def test_clean_session(self):
        log = [{"t": 0, "type": "launch"}] + self.wins(600, 5, 2) + [{"t": 700, "type": "interstitial"}]
        log += self.wins(760, 7, 2) + [{"t": 840, "type": "interstitial"}]
        self.assertEqual(ad.check_log({}, log), [])

    def test_after_loss_and_too_soon(self):
        log = [{"t": 0, "type": "launch"}] + self.wins(600, 5, 2) + [{"t": 700, "type": "interstitial"}]
        log += self.wins(710, 7, 2, step=5) + [{"t": 725, "type": "level_loss"}, {"t": 730, "type": "interstitial"}]
        self.assertTrue({"inter-after-loss", "inter-interval"} <= codes(ad.check_log({}, log)))

    def test_grace_start_level_and_rewarded_gap(self):
        log = [{"t": 0, "type": "launch"}] + self.wins(100, 1, 2) + [{"t": 200, "type": "rewarded"},
                                                                     {"t": 220, "type": "interstitial"}]
        self.assertTrue({"inter-grace", "inter-start", "inter-after-rewarded"} <= codes(ad.check_log({}, log)))

    def test_after_purchase_and_launch(self):
        log = self.wins(600, 5, 2) + [{"t": 700, "type": "remove_ads_purchased"},
                                      {"t": 900, "type": "launch"}, {"t": 903, "type": "interstitial"},
                                      {"t": 905, "type": "app_open"}]
        found = codes(ad.check_log({}, log))
        self.assertTrue({"inter-after-purchase", "inter-at-launch", "app-open-after-purchase"} <= found)

    def test_frequency_every_n_wins(self):
        log = self.wins(600, 5, 2) + [{"t": 700, "type": "interstitial"}] + self.wins(800, 7, 1) + [{"t": 900, "type": "interstitial"}]
        self.assertEqual(codes(ad.check_log({}, log)), {"inter-frequency"})

    def test_app_open_interval(self):
        log = [{"t": 1000, "type": "app_open"}, {"t": 1100, "type": "app_open"}]
        self.assertEqual(codes(ad.check_log({}, log)), {"app-open-interval"})


if __name__ == "__main__":
    unittest.main()
