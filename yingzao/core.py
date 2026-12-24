"""营造 —— 页面装修算子 v1

道统出处：宋《营造法式》，李诫奉敕修造，「以材为祖」，
材分既定，营造有法，风格可易而构架不移。

工程映射：体系页面装修层。核心令牌冻结（结构色不可改）、
风格包登记与校验（必填令牌齐备）、风格套用（只覆写可变令牌）、
换肤留痕。

铭文：以材为祖，营造有法。
"""

from __future__ import annotations

import copy
from typing import Any, Dict, List, Optional

PROTECTED_TOKENS = ("layout", "structure")
"""冻结令牌：核心结构，风格包不得触碰。"""


class YingzaoError(Exception):
    """营造算子业务异常。"""


class YingzaoWorkshop:
    """营造作坊：风格包管理与换肤。

    - register_theme：登记风格包（令牌字典），须含必填可变令牌，
      且不得触碰冻结令牌。
    - apply：套用风格，输出 = 冻结令牌 + 风格令牌，核心不动。
    - themes：已登记风格清单。
    """

    REQUIRED_TOKENS = ("primary_color", "font")

    def __init__(self, core_tokens: Dict[str, Any]) -> None:
        self.core_tokens = copy.deepcopy(core_tokens)
        self.themes: Dict[str, Dict[str, Any]] = {}
        self.events: List[Dict[str, Any]] = []

    def _log(self, kind: str, detail: Dict[str, Any]) -> None:
        self.events.append({"kind": kind, "detail": detail})

    def register_theme(self, name: str, tokens: Dict[str, Any]) -> None:
        """登记风格包。缺必填令牌或触碰冻结令牌即拒。"""
        if not name.strip():
            raise YingzaoError("风格名不可为空")
        for key in self.REQUIRED_TOKENS:
            if key not in tokens:
                raise YingzaoError(f"风格包缺必填令牌：{key}")
        for key in PROTECTED_TOKENS:
            if key in tokens:
                raise YingzaoError(f"风格包不得触碰冻结令牌：{key}")
        self.themes[name] = copy.deepcopy(tokens)
        self._log("theme_registered", {"name": name})

    def apply(self, name: str) -> Dict[str, Any]:
        """套用风格：冻结令牌原样保留，可变令牌由风格包供给。"""
        if name not in self.themes:
            raise YingzaoError(f"作坊无此风格：{name!r}")
        styled = copy.deepcopy(self.core_tokens)
        styled.update(copy.deepcopy(self.themes[name]))
        self._log("applied", {"name": name})
        return styled

    def themes_list(self) -> List[str]:
        """已登记风格名清单。"""
        return sorted(self.themes)

    def ledger(self) -> List[Dict[str, Any]]:
        """导出事件留痕（只读深拷贝）。"""
        return copy.deepcopy(self.events)
