# 高尚插件合集 · GaoShang-Tools

**9 个节点，一个包。** 把高尚（GaoShang）做的 ComfyUI 插件全部装进同一个 `custom_nodes` 文件夹，不用再装三四个包、也不用担心互相打架。

> 本仓库合并了原 **ComfyUI-Gaoshang-Pose**（姿势编辑器）与 **GS-prompt-extend**（GS 提示词工作台）的全部功能，并新增「高尚-按图定尺寸」。装这一个就够了，旧的不用再装。

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![ComfyUI](https://img.shields.io/badge/ComfyUI-custom--node-blue.svg)](https://github.com/comfyanonymous/ComfyUI)
[![Nodes](https://img.shields.io/badge/nodes-9-orange.svg)](#节点一览)

![高尚姿势编辑器](packs/pose/docs/images/hero.jpg)

---

## 节点一览

| # | 节点 | 分类 | 作用 |
|---|---|---|---|
| 1 | **高尚姿势编辑器** | 高尚/姿态与机位 | 1–9 人独立摆姿，3D 人偶拖拽、站位、转身，一站式出姿态图 |
| 2 | **高尚机位与姿态** | 高尚/姿态与机位 | 1–3 人摆姿 + 共用机位，直接出提示词与姿态图 |
| 3 | **高尚 Qwen2.1 人物与姿态编码** | 高尚/姿态与机位 | Qwen-Image 2.1 专用，把人物参考图与姿态图绑定成 CONDITIONING |
| 4 | **高尚 Qwen2.1 GGUF CLIP加载器** | 高尚/加载器 | 加载 Qwen2.1 的 GGUF 版文本编码器，省显存 |
| 5 | **高尚-按图定尺寸** | 高尚/尺寸 | 图片连进来自动算宽高，替代每次手选宽高比 |
| 6 | **抖音高尚-忽略多组** | 高尚/编组 | 一排开关批量控制工作流里各个编组的 忽略/旁路 |
| 7 | **高尚 GS 模型加载器** | 高尚/提示词 | 一个节点选 GGUF 主模型 + mmproj + 参数 |
| 8 | **高尚 GS 提示词工作台** | 高尚/提示词 | `@` 引用已连线参考图、一键扩写成 MiniMax H3 提示词 |
| 9 | **高尚 GS 模型卸载器** | 高尚/提示词 | 扩写完成立刻释放 llama.cpp 显存/内存，任意输入输出透传 |

所有节点都在 **添加节点 → 右键 → 高尚** 下面，按上面的分类分组。

---

## 各节点介绍

### 1. 高尚姿势编辑器

节点类型 `GaoshangQwenFreePose`，最多 **9 个人物参考图 + 9 个人偶**，按彩色编号选择后独立摆姿、调体型、调站位。

![姿势编辑器界面](packs/pose/docs/images/editor.jpg)

- **移动人物站位**：选彩色编号后，画框里按住左键拖动整个人物
- **左右方向键**转身（每次 5°），**上下方向键**前后站位（↑ 远离镜头，↓ 靠近镜头），**Shift + 方向键**微调
- **调整人物关节**：拖关节摆姿，拖空白处转视角；Shift + 拖仍可整体移动
- **移动／旋转相框**：左键旋转观察视角，右键/中键平移，滚轮缩放，光标压在人物上也不会误改姿势
- 所有操作只影响当前选中人物，支持撤销；「回到正面视角」一键复位；「应用到节点」保存全部人物

输入约定：`reference_image` 是 1 号人物，姿势图为 `image1`，人物图为 `image2–image10`。单人沿用原 LoRA 指令，多人按颜色自动绑定身份。

> 工作流示例：`packs/pose/workflows/高尚-1-9人自由姿势编辑.json`

完整链路：**骨架 → 人偶 → 换上你的人物 → 一键出图**

![姿势到成片](packs/pose/docs/images/showcase-v2.jpg)

### 2. 高尚机位与姿态

节点类型 `GaoshangPoseStudio`，支持 **1–3 人**独立摆姿、站位与共用机位。

- 提示词接 `prompt`，拍摄框人偶姿态图接 `image_2`，原图直接接 `image_1`
- 只想调视角时，不接姿态图输出即可
- 返回：提示词、姿态图、原图

### 3. 高尚 Qwen2.1 人物与姿态编码

节点类型 `GaoshangQwenPose`，**Qwen-Image 2.1 专用**。

- 人物参考图连续接 1–3 张，内部自动把人偶参考图放到最后一张并绑定正向提示词
- 单图多人：所有人共用图 1；多图：按人物列表顺序对应
- 编辑器里上传的图只用于骨架适配，**不替代**这些图像输入
- 返回：正向 CONDITIONING、负向 CONDITIONING、LATENT、提示词、姿态图、原图

### 4. 高尚 Qwen2.1 GGUF CLIP加载器

节点类型 `GaoshangQwen21GGUFCLIP`，输出 `CLIP`。给低显存环境用 GGUF 量化版 Qwen2.1 文本编码器，免去加载完整 fp16 权重。

### 5. 高尚-按图定尺寸

节点类型 `GaoShangSizeFromImage`。**再也不用每张图手选一次宽高比。**

图片连进 `图像` 输入，直接输出 **宽度 / 高度 / 尺寸信息** 三个口，接到采样器或空 latent 上即可。

| 参数 | 说明 |
|---|---|
| 模式 | `按目标百万像素`（按面积算）/ `跟随原图尺寸`（按原图像素） |
| 目标百万像素 | 默认 1.0 MP，1K 图约 0.78 MP，2K 约 3.1 MP |
| 倍数 | 对齐倍数，默认 32；SDXL 用 64 |
| 长边上限 | 0 = 不限，防止超大图撑爆显存 |

算法在目标尺寸附近 ±2 格枚举，**优先保证宽高比**，其次面积误差最小。实测：1080×1920 → 768×1376（比例偏差 0.78%）；4032×3024 → 1152×864（精确 4:3）。

### 6. 抖音高尚-忽略多组

节点类型 `抖音高尚-忽略多组`。后端是空壳 `OUTPUT_NODE`，交互全在前端。

一排开关对应工作流里的每个编组（Group），点一下批量切换 **忽略 / 旁路 / 正常**，跑对照实验、关掉不用的分支特别快。

### 7. 高尚 GS 模型加载器

节点类型 `GS_LLM_Loader`。一个节点里选 **GGUF 主模型 + mmproj + 参数**，不用拼两个加载器。

| 参数 | 建议 |
|---|---|
| 最大边长 | 默认 1024，调小提速省显存 |
| GPU 层数 | `-1` 尽量上 GPU，显存不够改小 |
| KV 缓存 K/V 类型 | 默认 F16，`q8_0` 省显存 |
| 输出 think 块 | 默认关，开启保留思考过程 |

模型放 `ComfyUI/models/LLM/`（目录不存在时插件自动创建）。加载器靠文件名里含 `mmproj` 四字符来识别投影文件，所以同时启用多个模型时建议给 mmproj 加家族前缀，例如 `qwen35-mmproj-BF16.gguf`。

### 8. 高尚 GS 提示词工作台

节点类型 `GS_H3_Workbench`，本合集的招牌。

- **`@` 引用**：输入 `@` 弹出 H3 节点上**已连线**的参考素材，`ref_image_N` → `<Picture N>`、`ref_video_N` → `<Video N>`、`ref_audio_N` → `<Audio N>`、`first_frame` → `<Picture 1>`、`last_frame` → `<Picture 2>`。没连线的灰槽位不显示
- 选中即插入标记，对应图片会从 `ComfyUI/input` 自动加载喂给视觉模型，**不用手动连 IMAGE 线**
- **一键扩写**：模型口接上加载器，Queue Prompt 直接出结构化 MiniMax H3 提示词；不接模型时就是纯提示词框，原样输出

任务模式：

| 模式 | 说明 | 输出 |
|---|---|---|
| `full_ref` | 全参考（图 + 视频 + 音频） | 6 字段 |
| `T2VA` | 文生视频 | 4 段 |
| `I2VA` | 首帧图生视频 | 4 段 |
| `FL2VA` | 首尾帧视频 | 4 段 |
| `L2VA` | 尾帧图生视频 | 4 段 |

### 9. 高尚 GS 模型卸载器

节点类型 `GS_LLM_Unload`。接在工作台后面，**提示词一生成就把 llama.cpp 放掉**，不占显存内存。任意输入 → 任意输出透传，带 `OUTPUT_NODE` 标记，后面什么都不接也会执行。

---

## 安装

### 方式一：git clone（推荐）

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/GStaaaaa/GaoShang-Tools.git
```

### 方式二：手动

下载本仓库压缩包，解压出 `GaoShang-Tools` 文件夹整个放进 `ComfyUI/custom_nodes/`。

装完 **完全重启 ComfyUI**，浏览器 `Ctrl+Shift+R` 硬刷新，添加节点里搜索「高尚」即可。

> ⚠️ 目录名保持英文 `GaoShang-Tools`，不要改成中文。部分 ComfyUI 版本会因中文路径让前端脚本 404，编辑器按钮直接消失。

---

## 依赖

| 功能 | 依赖 |
|---|---|
| 姿势编辑器 / GS 提示词工作台 | `llama-cpp-python == 0.3.40`（版本锁死，新版本对话处理器不兼容） |
| 模型放置 | `ComfyUI/models/LLM/` |
| 姿势图库 | 在 `packs/pose/高尚姿势图库`，运行时自动复制到 `ComfyUI/input/gaoshang_openpose` |

装依赖（Windows 便携版，在 ComfyUI 根目录执行）：

```bat
python_embeded\python.exe -m pip install llama-cpp-python==0.3.40 --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cu124
```

纯 CPU 机器去掉 `--extra-index-url ...` 那一段。验证：

```bat
python_embeded\python.exe -c "from llama_cpp import Llama; print('ok')"
```

判别装的是不是 GPU 版：看 `python_embeded\Lib\site-packages\llama_cpp\lib\` 里有没有 `ggml-cuda.dll`。

模型（HuggingFace）：

| 角色 | 主模型 | mmproj | 仓库 |
|---|---|---|---|
| 轻量试跑 | `Qwen3.5-4B-Q4_K_M.gguf` | `mmproj-BF16.gguf` | [unsloth/Qwen3.5-4B-GGUF](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF) |
| 推荐主力 | `Qwen3.5-9B-Q8_0.gguf` | `mmproj-BF16.gguf` | [unsloth/Qwen3.5-9B-GGUF](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF) |
| Gemma4 | `gemma-4-12b-it-Q8_0.gguf` | `mmproj-BF16.gguf` | [unsloth/gemma-4-12b-it-GGUF](https://huggingface.co/unsloth/gemma-4-12b-it-GGUF) |

主模型和 mmproj 必须**成对**下载（9B 主模型不能配 4B 的 mmproj）。加载器里「模型系列」要与文件名匹配：`Qwen3.5-*` 选 `Qwen3.5-VL`，`gemma-4-*` 选 `Gemma4`。

缺依赖时插件不会让 ComfyUI 崩，9 个节点照常注册，只有运行到相关节点才给中文提示。

---

## 目录结构

```
GaoShang-Tools/
├── __init__.py              # 统一入口：加载 nodes/ 与 packs/，汇总节点映射
├── nodes/                   # 单文件节点
│   └── 按图定尺寸.py
├── packs/                   # 原独立插件整体搬入，包内相对 import 保持原样
│   ├── pose/                # 姿态编辑器（含 高尚姿势图库、内置姿势、工作流示例）
│   ├── douyin/              # 忽略多组
│   └── gs_prompt/           # GS 提示词工作台三件套
├── web/                     # 三个包的前端资源合并到同一根，ComfyUI 统一挂载
│   ├── gaoshang_pose_v3.js
│   ├── editor/
│   ├── vnccs/               # 3D 姿态编辑器资源（含 82MB MakeHuman 姿势模型）
│   ├── js/                  # 忽略多组
│   └── gs_workbench.js
└── README.md
```

ComfyUI 只认顶层包的一个 `WEB_DIRECTORY`，所以三个包的前端统一挂在 `web/` 下，由 `/extensions/GaoShang-Tools/web/` 提供。

---

## 常见问题

**Q：节点没出现？**
先确认 `custom_nodes/GaoShang-Tools/__init__.py` 存在，重启后看控制台有没有 `[高尚合集] 共注册 9 个节点`。有报错就看堆栈里是哪个 pack。

**Q：编辑器按钮不见了 / 白屏？**
目录名不要改中文；换浏览器硬刷新 `Ctrl+Shift+R`。

**Q：姿势编辑器里图上传了但没生效？**
编辑器内上传只用于骨架适配，真正参考图要接在节点的 `image2–image10` 上。

**Q：跑扩写报错提示缺 llama-cpp？**
按上面「依赖」装 `0.3.40`，别装最新版。

**Q：从旧插件迁过来，工作流打不开？**
旧节点不会自动变成新节点。请用 `packs/pose/workflows/` 里的示例工作流，重新拖一遍新版节点。

---

## 更新记录

- **v1.0.0（2026-11-27）** 三个独立插件合并为一个包，新增「高尚-按图定尺寸」；分类统一到「高尚」下；子包 web 副本去重（省约 91MB）

历史版本请看原仓库的 CHANGELOG。

---

## 授权

本仓库代码以 [MIT](LICENSE) 授权。第三方组件（three.js、MakeHuman 姿势模型、VNCCS 姿态资源、Goohaitools「忽略多组」复刻）各自遵循其许可证，详见 `packs/pose/LICENSE`、`web/vnccs/LICENSE`、`web/editor/vendor/LICENSE` 及对应 `.md` 说明。

---

## 联系作者

作者：**高尚（GStaaaaa）**

安装、模型下载、报错或功能建议，欢迎在本仓库提 [Issue](https://github.com/GStaaaaa/GaoShang-Tools/issues)。
