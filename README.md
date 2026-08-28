# Datawhale OpenCV 学习笔记

> 📚 Datawhale 开源AI课程 — 计算机视觉方向学习笔记

本仓库纪录了学习 Datawhale 平台 [OpenCV 课程](https://www.datawhale.cn/learn/content/52/819) 过程中的笔记与代码实践。

## 📂 目录结构

```
datawhale-opencv-notes/
├── 01 图像插值算法/          # 第一章：图像插值算法笔记
│   └── 01 OpenCV框架与图像插值算法.md
├── opencv-code-py/           # Python 代码实践
│   └── resizepy.py           # 图像缩放与插值演示代码
├── image/                    # 样例图片
│   └── yuner.png
└── README.md
```

## 📖 内容概览

### 01 图像插值算法

本章覆盖了图像几何变换中的核心插值算法，内容包括：

| 插值方法 | 特点 | 适用场景 |
|---------|------|---------|
| **最近邻插值** (INTER_NEAREST) | 速度快，但可能出现块状效应 | 对质量要求不高的实时处理 |
| **双线性插值** (INTER_LINEAR) | 默认方法，质量与速度均衡 | 通用场景 |
| **三次样条插值** (INTER_CUBIC) | 质量高，计算量大 | 高质量放大 |
| **区域插值** (INTER_AREA) | 缩小图像效果较好 | 图像缩小 |
| **Lanczos插值** (INTER_LANCZOS4) | 高质量，计算量最大 | 高精度需求 |

核心概念：
- **向前映射法**：从原图坐标计算目标图坐标（适用于镜像、平移）
- **向后映射法**：从目标图坐标反算原图坐标（适用于旋转、缩放），解决漏点问题

### 代码实践

`opencv-code-py/resizepy.py` 演示了使用 OpenCV 的 `cv.resize()` 函数，通过不同插值方法对图像进行缩放操作。

## 🚀 快速开始

```bash
# 安装依赖
pip install opencv-python

# 运行示例
python opencv-code-py/resizepy.py
```

## 📌 参考

- [Datawhale 开源课程](https://www.datawhale.cn/)
- [OpenCV 官方文档](https://docs.opencv.org/)