# -*- coding: utf-8 -*-
"""
抖音高尚 - 忽略多组
====================
复刻自 goohai/Goohaitools-comfyui (GPL-3.0) 的『忽略多组』节点。
原项目: https://github.com/goohai/Goohaitools-comfyui

后端只提供一个空壳 OUTPUT_NODE；全部交互逻辑在前端
web/js/gaoshang_ignore_groups.js 中实现。
"""

__version__ = "1.0.0"

WEB_DIRECTORY = "./web"


class IgnoreGroupsDouyinGaoshang:
    """抖音高尚-忽略多组 — 用开关批量控制工作流中各编组(Group)的 忽略/旁路 状态"""

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {}}

    RETURN_TYPES = ()
    FUNCTION = "execute"
    CATEGORY = "高尚/编组"
    OUTPUT_NODE = True

    def execute(self):
        return ()


NODE_CLASS_MAPPINGS = {
    "抖音高尚-忽略多组": IgnoreGroupsDouyinGaoshang,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "抖音高尚-忽略多组": "抖音高尚-忽略多组",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]

print("\033[92m[抖音高尚工具箱]\033[0m \033[93m忽略多组\033[0m loaded")
