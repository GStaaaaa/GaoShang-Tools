"""
高尚 - 按图定尺寸
用输入图片的宽高比自动计算输出尺寸，替代 ComfyUI 内置的「分辨率选择器」。
图片连进来，不用再手动选宽高比。
"""

import math
from math import gcd


class GaoShangSizeFromImage:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "图像": ("IMAGE",),
                "模式": (["按目标百万像素", "跟随原图尺寸"], {"default": "按目标百万像素"}),
                "目标百万像素": ("FLOAT", {"default": 1.0, "min": 0.01, "max": 64.0, "step": 0.01}),
                "倍数": ("INT", {"default": 32, "min": 1, "max": 256, "step": 1}),
            },
            "optional": {
                "长边上限": ("INT", {"default": 0, "min": 0, "max": 8192, "step": 64}),
            },
        }

    RETURN_TYPES = ("INT", "INT", "STRING")
    RETURN_NAMES = ("宽度", "高度", "尺寸信息")
    FUNCTION = "calculate"
    CATEGORY = "高尚/尺寸"

    @staticmethod
    def _align(target_w, target_h, ratio, area, multiple):
        """
        把尺寸对齐到 multiple 的整数倍。
        在目标附近 ±2 格范围内枚举，优先保证宽高比误差最小，其次面积误差最小。
        """
        base_w = max(1, int(round(target_w / multiple)))
        base_h = max(1, int(round(target_h / multiple)))

        best = None
        for dw in (-2, -1, 0, 1, 2):
            for dh in (-2, -1, 0, 1, 2):
                cw = base_w + dw
                ch = base_h + dh
                if cw < 1 or ch < 1:
                    continue
                w = cw * multiple
                h = ch * multiple

                ratio_err = abs(math.log((w / h) / ratio))
                if area and area > 0:
                    area_err = abs(math.log((w * h) / area))
                else:
                    area_err = 0.0

                # 比例权重远高于面积，用户要的是「比例别跑偏」
                score = ratio_err * 100.0 + area_err * 10.0
                if best is None or score < best[0]:
                    best = (score, w, h)

        if best is None:
            return max(multiple, int(round(target_w))), max(multiple, int(round(target_h)))
        return best[1], best[2]

    def calculate(self, 图像, 模式, 目标百万像素, 倍数, 长边上限=0):
        h = int(图像.shape[1])
        w = int(图像.shape[2])
        if w <= 0 or h <= 0:
            raise ValueError("输入图像尺寸无效")

        ratio = w / h
        src_area = float(w * h)

        if 模式 == "跟随原图尺寸":
            target_w, target_h = float(w), float(h)
            area = src_area
        else:
            area = float(目标百万像素) * 1024.0 * 1024.0
            target_h = math.sqrt(area / ratio)
            target_w = target_h * ratio

        # 长边上限：先等比压下来，再对齐
        if 长边上限 and max(target_w, target_h) > 长边上限:
            s = float(长边上限) / max(target_w, target_h)
            target_w *= s
            target_h *= s
            area = target_w * target_h

        out_w, out_h = self._align(target_w, target_h, ratio, area, int(倍数))
        out_w = max(1, out_w)
        out_h = max(1, out_h)

        g = gcd(out_w, out_h)
        info = "{}×{}（{}:{}）| 原图 {}×{}".format(
            out_w, out_h, out_w // g, out_h // g, w, h
        )
        return (out_w, out_h, info)


NODE_CLASS_MAPPINGS = {
    "GaoShangSizeFromImage": GaoShangSizeFromImage,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "GaoShangSizeFromImage": "高尚-按图定尺寸",
}
