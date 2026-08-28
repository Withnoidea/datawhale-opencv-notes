---
title: "OpenCV-课程详情"
source: "https://www.datawhale.cn/learn/content/52/819"
author:
  - "[[osos]]"
published:
created: 2026-08-28
description: "Datawhale 开源AI课程：从小白入门到项目实战，免费学习AIGC、LLM、机器学习、深度学习、数据分析、计算机视觉、自然语言处理、SQL 与大数据工程等热门技术。通过案例与实战，帮助学习者掌握 AI 思维与实战能力。"
tags:
  - "clippings"
---
阅读模式

讨论模式

## 01 OpenCV框架与图像插值算法

## 1.1 简介

  在图像处理中，平移变换、旋转变换以及放缩变换是一些基础且常用的操作。这些几何变换并不改变图象的象素值，只是在图象平面上进行象素的重新排列。在一幅输入图象 $[u，v]$ 中，灰度值仅在整数位置上有定义。然而，输出图象$[x，y]$的灰度值一般由处在非整数坐标上的 $（u，v）$ 值来决定。这就需要插值算法来进行处理，常见的插值算法有最近邻插值、双线性插值和三次样条插值。

```
1.输出像素：整数(x，y）（新图上实实在在的像素)
2.几何逆变换：(x, y)→(u,v)，算出来的(u,v) 大多是小数(非整数)
3. 原图只有整数坐标才有像素值，小数位置没有像素
4.使用插值（最近邻／双线性／三次样条），用周边整数像素，估算(u，v)灰度
5.把估算得到灰度赋值给输出(x，y)
```

## 1.2 学习目标

- 了解插值算法与常见几何变换之间的关系
- 理解插值算法的原理
- 掌握OpenCV框架下插值算法API的使用

## 1.3 内容介绍

1. 插值算法原理介绍
2. OpenCV代码实践
	- cv.resize()各项参数及含义
3. 动手实现（由读者自己完成）

## 1.4 算法理论介绍与推荐

### 1.4.1 最近邻插值算法原理

  最近邻插值，是指将目标图像中的点，对应到源图像中后，找到最相邻的整数点，作为插值后的输出。

![图片](https://datawhale-business.oss-cn-hangzhou.aliyuncs.com/3/dashboard/1727954437422/image.png)

  如上图所示，目标图像中的某点投影到原图像中的位置为点P,此时易知， $f(P) = f(Q11)$.

**一个例子：**

  如下图所示，将一幅3X3的图像放大到4X4，用 $f(x, y)$ 表示目标图像， $h(x, y)$ 表示原图像，我们有如下公式：

$$
\begin{array}{c}
f(dst_{X}, dst_{Y}) = h(\frac{dst_{X}src_{Width}}  {dst_{Width}}, \frac{dst_{Y}src_{Height}} {dst_{Height}})
\end{array}
$$
 
$$
\begin{array}{c}
f(0,0)=h(0,0) \\
f(0,1)=h(0,0.75)=h(0,1) \\
f(0,2)=h(0,1.50)=h(0,2) \\
f(0,3)=h(0,2.25)=h(0,2) \\
...\\
\end{array}
$$
 ![图片](https://datawhale-business.oss-cn-hangzhou.aliyuncs.com/3/dashboard/1727954552674/image.png)

**缺点：** 用该方法作放大处理时，在图象中可能出现明显的块状效应

![imag:frac: 80%](https://datawhale-business.oss-cn-hangzhou.aliyuncs.com/3/dashboard/1727954570037/image.png)

### 1.4.2 双线性插值

  在讲双线性插值之前先看以一下线性插值，线性插值多项式为：

$$
f(x)=a_{1} x+a_{0}
$$
 ![图片](https://datawhale-business.oss-cn-hangzhou.aliyuncs.com/3/dashboard/1727954585076/image.png) 
$$
y=y_{0}+\left(x-x_{0}\right) \frac{y_{1}-y_{0}}{x_{1}-x_{0}}=y_{0}+\frac{\left(x-x_{0}\right) y_{1}-\left(x-x_{0}\right) y_{0}}{x_{1}-x_{0}}
$$

  双线性插值就是线性插值在二维时的推广,在两个方向上做三次线性插值，具体操作如下图所示：

![图片](https://datawhale-business.oss-cn-hangzhou.aliyuncs.com/3/dashboard/1727954603873/image.png)

  令 $f(x，y)$ 为两个变量的函数，其在单位正方形顶点的值已知。假设我们希望通过插值得到正方形内任意点的函数值。则可由双线性方程: $ $f(x, y)=a x+b y+c x y+d$ $

  来定义的一个双曲抛物面与四个已知点拟合。

  首先对上端的两个顶点进行线性插值得：

$$
f(x, 0)=f(0,0)+x[f(1,0)-f(0,0)]
$$

  类似地，再对底端的两个顶点进行线性插值有： $ $f(x, 1)=f(0,1)+x[f(1,1)-f(0,1)]$ $

  最后，做垂直方向的线性插值，以确定：

$$
f(x, y)=f(x, 0)+y[f(x, 1)-f(x, 0)]
$$

  整理得：

$$
\begin{array}{l}
f(x, y)=[f(1,0)-f(0,0)] x+[f(0,1)-f(0,0)] y \\
+[f(1,1)+f(0,0)-f(0,1)-f(1,0)] x y+f(0,0)
\end{array}
$$

### 1.4.3 映射方法

**向前映射法**

  可以将几何运算想象成一次一个象素地转移到输出图象中。如果一个输入象素被映射到四个输出象素之间的位置，则其灰度值就按插值算法在4个输出象素之间进行分配。称为向前映射法，或象素移交影射。

💡

Attention

从原图象坐标计算出目标图象坐标镜像、平移变换使用这种计算方法

**向后映射法**

  向后映射法（或象素填充算法）是输出象素一次一个地映射回到输入象素中，以便确定其灰度级。如果一个输出象素被映射到4个输入象素之间，则其灰度值插值决定，向后空间变换是向前变换的逆。

💡

Attention

注：从结果图象的坐标计算原图象的坐标

- 旋转、拉伸、放缩可以使用
- 解决了漏点的问题，出现了马赛克

## 1.5 基于OpenCV的实现

### 1.5.1 C++

**函数原型：**

💡

Tip

void cv::resize(InputArray src, OutputArray dst, Size dsize, double fx=0, double fy=0, int interpolation=INTER\_LINEAR )

src:输入图像 dst:输出图像 dsize:输出图像尺寸 fx、fy:x,y方向上的缩放因子 INTER\_LINEAR：插值方法，总共五种

1. INTER\_NEAREST - 最近邻插值法
2. INTER\_LINEAR - 双线性插值法（默认）
3. INTER\_AREA - 基于局部像素的重采样(resampling using pixel area relation)。对于图像抽取(image decimation)来说，这可能是一个更好的方法。但如果是放大图像时，它和最近邻法的效果类似。
4. INTER\_CUBIC - 基于4x4像素邻域的3次插值法
5. INTER\_LANCZOS4 - 基于8x8像素邻域的Lanczos插值

**代码实践：**

```
#include <opencv2/opencv.hpp>
#include <iostream>

using namespace cv;
using namespace std;

int main(int argc, char* argv[])
{
    Mat img = imread("D:/image/yuner.jpg");
    if (img.empty())
    {
        cout << "无法读取图像" << endl;
        return 0;
    }

    int height = img.rows;
    int width = img.cols;
    // 缩小图像，比例为(0.2, 0.2)
    Size dsize = Size(round(0.2 * width), round(0.2 * height));
    Mat shrink;
    //使用双线性插值
    resize(img, shrink, dsize, 0, 0, INTER_LINEAR);

    // 在缩小图像的基础上，放大图像，比例为(1.5, 1.5)
    float fx = 1.5;
    float fy = 1.5;
    Mat enlarge1, enlarge2;
    resize(shrink, enlarge1, Size(), fx, fy, INTER_NEAREST);
    resize(shrink, enlarge2, Size(), fx, fy, INTER_LINEAR);

    // 显示
    imshow("src", img);
    imshow("shrink", shrink);
    imshow("INTER_NEAREST", enlarge1);
    imshow("INTER_LINEAR", enlarge2);
    waitKey(0);
    return 0;
}
```

**原图**

![图片](https://datawhale-business.oss-cn-hangzhou.aliyuncs.com/3/dashboard/1727954937504/image.png)

**0.2倍缩小，双线性插值**

![图片](https://datawhale-business.oss-cn-hangzhou.aliyuncs.com/3/dashboard/1727954980197/image.png)

**1.5倍放大，最近邻插值**

![图片](https://datawhale-business.oss-cn-hangzhou.aliyuncs.com/3/dashboard/1727954999895/image.png)

**1.5倍放大，双线性插值**

![图片](https://datawhale-business.oss-cn-hangzhou.aliyuncs.com/3/dashboard/1727955038879/image.png)

### 1.5.2 Python

**函数原型：**

💡

Attention

cv2.resize(src, dsize\[, dst\[, fx\[, fy\[, interpolation\]\]\]\])

**参数：**

<table><tbody><tr><td colspan="1" rowspan="1"><p>参数</p></td><td colspan="1" rowspan="1"><p>描述</p></td></tr><tr><td colspan="1" rowspan="1"><p>src</p></td><td colspan="1" rowspan="1"><p>【必需】原图像</p></td></tr><tr><td colspan="1" rowspan="1"><p>dsize</p></td><td colspan="1" rowspan="1"><p>【必需】输出图像所需大小</p></td></tr><tr><td colspan="1" rowspan="1"><p>fx</p></td><td colspan="1" rowspan="1"><p>【可选】沿水平轴的比例因子</p></td></tr><tr><td colspan="1" rowspan="1"><p>fy</p></td><td colspan="1" rowspan="1"><p>【可选】沿垂直轴的比例因子</p></td></tr><tr><td colspan="1" rowspan="1"><p>interpolation</p></td><td colspan="1" rowspan="1"><p>【可选】插值方式</p></td></tr></tbody></table>

**插值方式：**

<table><tbody><tr><td colspan="1" rowspan="1"></td><td colspan="1" rowspan="1"></td></tr><tr><td colspan="1" rowspan="1"><p>cv.INTER_NEAREST</p></td><td colspan="1" rowspan="1"><p>最近邻插值</p></td></tr><tr><td colspan="1" rowspan="1"><p>cv.INTER_LINEAR</p></td><td colspan="1" rowspan="1"><p>双线性插值</p></td></tr><tr><td colspan="1" rowspan="1"><p>cv.INTER_CUBIC</p></td><td colspan="1" rowspan="1"><p>基于4x4像素邻域的3次插值法</p></td></tr><tr><td colspan="1" rowspan="1"><p>cv.INTER_AREA</p></td><td colspan="1" rowspan="1"><p>基于局部像素的重采样</p></td></tr></tbody></table>

💡

Attention

通常，缩小使用cv.INTER\_AREA，放缩使用cv.INTER\_CUBIC(较慢)和cv.INTER\_LINEAR(较快效果也不错)。默认情况下，所有的放缩都使用cv.INTER\_LINEAR。

**代码实践：**

```
import cv2
 
if __name__ == "__main__":
    img = cv2.imread('D:/image/yuner.jpg', cv2.IMREAD_UNCHANGED)
    
    print('Original Dimensions : ',img.shape)
    
    scale_percent = 30       # percent of original size
    width = int(img.shape[1] * scale_percent / 100)
    height = int(img.shape[0] * scale_percent / 100)
    dim = (width, height)
    # resize image
    resized = cv2.resize(img, dim, interpolation = cv2.INTER_LINEAR)

    fx = 1.5
    fy = 1.5

    resized1 = cv2.resize(resized, dsize=None, fx=fx, fy=fy, interpolation = cv2.INTER_NEAREST)
    
    resized2 = cv2.resize(resized, dsize=None, fx=fx, fy=fy, interpolation = cv2.INTER_LINEAR)
    print('Resized Dimensions : ',resized.shape)
    
    cv2.imshow("Resized image", resized)
    cv2.imshow("INTER_NEAREST image", resized1)
    cv2.imshow("INTER_LINEAR image", resized2)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
```

**0.3倍缩小，双线性插值**

![图片](https://datawhale-business.oss-cn-hangzhou.aliyuncs.com/3/dashboard/1727955107671/image.png)

**1.5倍放大，最近邻插值**

![图片](https://datawhale-business.oss-cn-hangzhou.aliyuncs.com/3/dashboard/1727955136220/image.png)

**1.5倍放大，双线性插值**

![图片](https://datawhale-business.oss-cn-hangzhou.aliyuncs.com/3/dashboard/1727955154262/image.png)
- 推荐书籍：学习OpenCV中文版
- 推荐博客：https://blog.csdn.net/hongbin\_xu/category\_6936122.html

## 1.6 总结

  插值算法是很多几何变换的基础和前置条件，对插值算法细节的掌握有助于对其他算法的理解，为自己的学习打下坚实的基础。

---

**Task01 OpenCV框架与图像插值算法 END.**

\--- ***By: Aaron***

博客： [https://sandy1230.github.io/](https://www.datawhale.cn/learn/content/52/link)

博客： [https://blog.csdn.net/weixin\_39940512](https://www.datawhale.cn/learn/content/52/link)

章节内容

01 OpenCV框架与图像插值算法

1.1 简介

1.2 学习目标

1.3 内容介绍

1.4 算法理论介绍与推荐

1.4.1 最近邻插值算法原理

1.4.2 双线性插值

1.4.3 映射方法

1.5 基于OpenCV的实现

1.5.1 C++

1.5.2 Python

1.6 总结

ljq\_driver: 已连接