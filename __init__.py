# -*- coding: utf-8 -*-
"""
高尚插件合集 (GaoShang-Tools)
==============================
把高尚做的 ComfyUI 插件收进同一个包，只占 custom_nodes 一个文件夹。

包含：
    姿态与机位  -> packs/pose        （机位姿态编辑器 / Qwen 姿态编码 / GGUF CLIP）
    编组        -> packs/douyin      （抖音高尚-忽略多组）
    提示词      -> packs/gs_prompt   （高尚 GS 模型加载器 / 提示词工作台 / 卸载器）
    尺寸        -> nodes/按图定尺寸   （按参考图自动算宽高）

前端资源全部合并到 web/，由 ComfyUI 统一挂载为 /extensions/GaoShang-Tools/web/
"""

import importlib.util
import sys
import traceback
from pathlib import Path

BASE_DIR = Path(__file__).parent
NODES_DIR = BASE_DIR / "nodes"
PACKS_DIR = BASE_DIR / "packs"

PACKAGE = __package__ or __name__

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

WEB_DIRECTORY = "./web"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]


def _register(module, label):
    """把一个模块的节点映射并入合集，同名时保留先加载的并提示。"""
    maps = getattr(module, "NODE_CLASS_MAPPINGS", None)
    names = getattr(module, "NODE_DISPLAY_NAME_MAPPINGS", None)

    if isinstance(maps, dict):
        dup = set(NODE_CLASS_MAPPINGS) & set(maps)
        if dup:
            print("[高尚合集] {} 的节点 ID 与已有重复，已跳过: {}".format(label, sorted(dup)))
            maps = {k: v for k, v in maps.items() if k not in dup}
        NODE_CLASS_MAPPINGS.update(maps)

    if isinstance(names, dict):
        NODE_DISPLAY_NAME_MAPPINGS.update(names)


def _load(path, modname, as_package=False):
    """按文件路径加载模块；子包要带 submodule_search_locations，包内相对 import 才可用。"""
    kwargs = {}
    if as_package:
        kwargs["submodule_search_locations"] = [str(path.parent)]

    spec = importlib.util.spec_from_file_location(modname, str(path), **kwargs)
    if spec is None or spec.loader is None:
        raise ImportError("无法创建模块: {}".format(modname))

    module = importlib.util.module_from_spec(spec)
    sys.modules[modname] = module
    spec.loader.exec_module(module)
    return module


# ---------------------------------------------------------------- 单文件节点
if NODES_DIR.is_dir():
    for py_file in sorted(NODES_DIR.glob("*.py")):
        if py_file.name.startswith("_"):
            continue
        try:
            mod = _load(py_file, "{}.nodes.{}".format(PACKAGE, py_file.stem))
            _register(mod, py_file.name)
        except Exception:
            print("[高尚合集] 加载 nodes/{} 失败:".format(py_file.name))
            traceback.print_exc()


# ---------------------------------------------------------------- 子包
if PACKS_DIR.is_dir():
    packs_init = PACKS_DIR / "__init__.py"
    if packs_init.exists():
        try:
            _load(packs_init, "{}.packs".format(PACKAGE), as_package=True)
        except Exception:
            print("[高尚合集] 初始化 packs 失败:")
            traceback.print_exc()

    for pack_dir in sorted(PACKS_DIR.iterdir()):
        init_py = pack_dir / "__init__.py"
        if not pack_dir.is_dir() or not init_py.exists():
            continue
        try:
            mod = _load(init_py, "{}.packs.{}".format(PACKAGE, pack_dir.name), as_package=True)
            _register(mod, pack_dir.name)
            print("[高尚合集] 已加载 {}".format(pack_dir.name))
        except Exception:
            print("[高尚合集] 加载 packs/{} 失败:".format(pack_dir.name))
            traceback.print_exc()


print("[高尚合集] 共注册 {} 个节点".format(len(NODE_CLASS_MAPPINGS)))
