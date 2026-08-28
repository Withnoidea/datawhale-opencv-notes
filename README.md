# Datawhale OpenCV 学习笔记

> 📚 Datawhale 开源AI课程 — 计算机视觉方向学习笔记  
> 课程地址：[https://www.datawhale.cn/learn/content/52/819](https://www.datawhale.cn/learn/content/52/819)

本仓库记录了学习 Datawhale 平台 OpenCV 课程过程中的笔记与代码实践，从图像插值到几何变换，逐步深入计算机视觉基础。

## 📂 目录结构

```
datawhale-opencv-notes/
├── 01 OpenCV框架与图像插值算法.md   # 第一章：OpenCV框架与插值算法
├── 02 几何变换.md                   # 第二章：几何变换（旋转/平移/仿射）
├── image/
│   ├── lena.png                     # 经典 Lena 标准测试图
│   └── yuner.png                    # 样例图片
├── opencv-code-py/
│   ├── 01resizepy.py                # 图像缩放与插值演示代码
│   └── 02.py                        # 仿射变换（旋转+平移）手动实现与API对比
└── README.md
```

## 📖 内容概览

### 01 — OpenCV框架与图像插值算法

覆盖图像几何变换中的核心插值算法：

| 插值方法 | 特点 | 适用场景 |
|---------|------|---------|
| **最近邻插值** (INTER_NEAREST) | 速度快，但可能出现块状效应 | 对质量要求不高的实时处理 |
| **双线性插值** (INTER_LINEAR) | 默认方法，质量与速度均衡 | 通用场景 |
| **三次样条插值** (INTER_CUBIC) | 质量高，计算量大 | 高质量放大 |
| **区域插值** (INTER_AREA) | 缩小图像效果较好 | 图像缩小 |
| **Lanczos插值** (INTER_LANCZOS4) | 高质量，计算量最大 | 高精度需求 |

核心概念：**向前映射法** vs **向后映射法**，以及如何解决漏点问题。

### 02 — 几何变换

手动实现仿射变换的核心操作，并与 OpenCV API 进行对比：

- **图像旋转** — 中心旋转，反向映射 + 双线性插值
- **图像平移** — 自定义平移向量
- 使用经典 **Lena 测试图** 作为实验素材

## 💻 代码实践

| 文件 | 说明 |
|------|------|
| `opencv-code-py/01resizepy.py` | 使用 `cv.resize()` 演示不同插值方法的缩放效果 |
| `opencv-code-py/02.py` | 手动实现旋转和平移的仿射变换，与 OpenCV API 对比验证 |

## 🚀 快速开始

```bash
# 安装依赖
pip install opencv-python

# 运行图像插值示例
python opencv-code-py/01resizepy.py

# 运行几何变换示例
python opencv-code-py/02.py
```

## 📌 参考

- [Datawhale 开源课程](https://www.datawhale.cn/)
- [OpenCV 官方文档](https://docs.opencv.org/)
- [Lena测试图 — Wikipedia](https://en.wikipedia.org/wiki/Lenna)