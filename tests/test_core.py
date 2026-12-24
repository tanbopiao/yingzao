"""营造算子行为测试。"""

import unittest
from yingzao.core import YingzaoWorkshop, YingzaoError, PROTECTED_TOKENS


class TestYingzao(unittest.TestCase):
    def setUp(self):
        self.shop = YingzaoWorkshop({"layout": "三栏", "structure": "冻结"})

    def test_register_and_apply(self):
        self.shop.register_theme("青雅", {"primary_color": "#2A6", "font": "宋体"})
        styled = self.shop.apply("青雅")
        self.assertEqual(styled["primary_color"], "#2A6")
        self.assertEqual(styled["layout"], "三栏")

    def test_protected_token_rejected(self):
        with self.assertRaisesRegex(YingzaoError, "冻结"):
            self.shop.register_theme("越权", {"primary_color": "#333",
                                              "font": "黑体", "layout": "改"})

    def test_missing_required_token(self):
        with self.assertRaisesRegex(YingzaoError, "必填"):
            self.shop.register_theme("残包", {"primary_color": "#333"})

    def test_core_never_overridden(self):
        self.shop.register_theme("甲", {"primary_color": "#111", "font": "甲"})
        styled = self.shop.apply("甲")
        self.assertEqual(styled["structure"], "冻结")

    def test_unknown_theme(self):
        with self.assertRaises(YingzaoError):
            self.shop.apply("无此风格")

    def test_protected_constant(self):
        self.assertIn("layout", PROTECTED_TOKENS)


if __name__ == "__main__":
    unittest.main()
