import cv2
import numpy as np
import math


def bilinear_interpolate(src: np.ndarray, v: float, w: float):
    """
    双线性插值
    v: 原图x(列)，w:原图y(行)
    """
    h, w_src = src.shape[:2]
    if v < 0 or w < 0 or v >= w_src - 1 or w >= h - 1:
        return np.zeros(src.shape[-1], dtype=np.uint8) if len(src.shape)==3 else 0

    top = int(math.floor(w))
    bottom = int(math.ceil(w))
    left = int(math.floor(v))
    right = int(math.ceil(v))

    pw = w - top
    pv = v - left

    if len(src.shape) == 3:
        p00 = src[top, left].astype(np.float32)
        p01 = src[top, right].astype(np.float32)
        p10 = src[bottom, left].astype(np.float32)
        p11 = src[bottom, right].astype(np.float32)
    else:
        p00 = float(src[top, left])
        p01 = float(src[top, right])
        p10 = float(src[bottom, left])
        p11 = float(src[bottom, right])

    val = (1-pw)*(1-pv)*p00 + (1-pw)*pv*p01 + pw*(1-pv)*p10 + pw*pv*p11
    return np.clip(val, 0, 255).astype(np.uint8)


def affine_trans_rotate(src: np.ndarray, angle: float):
    """
    手动实现图像旋转（中心旋转，反向映射+双线性插值）
    :param src: 输入图像
    :param angle: 角度制
    :return: dst
    """
    angle_rad = math.radians(angle)
    h_src, w_src = src.shape[:2]

    # 计算输出图像尺寸
    dst_h = round(math.fabs(h_src * math.cos(angle_rad)) + math.fabs(w_src * math.sin(angle_rad)))
    dst_w = round(math.fabs(w_src * math.cos(angle_rad)) + math.fabs(h_src * math.sin(angle_rad)))

    if len(src.shape) == 3:
        dst = np.zeros((dst_h, dst_w, 3), dtype=np.uint8)
    else:
        dst = np.zeros((dst_h, dst_w), dtype=np.uint8)

    # T1：图像坐标 -> 笛卡尔坐标
    T1 = np.array([
        [1.0, 0.0, 0.0],
        [0.0, -1.0, 0.0],
        [-0.5 * w_src, 0.5 * h_src, 1.0]
    ], dtype=np.float64)

    # T2：笛卡尔坐标系顺时针旋转
    T2 = np.array([
        [math.cos(angle_rad), -math.sin(angle_rad), 0.0],
        [math.sin(angle_rad), math.cos(angle_rad), 0.0],
        [0.0, 0.0, 1.0]
    ], dtype=np.float64)

    # T3：笛卡尔坐标转回输出图像坐标
    T3 = np.array([
        [1.0, 0.0, 0.0],
        [0.0, -1.0, 0.0],
        [0.5 * dst_w, 0.5 * dst_h, 1.0]
    ], dtype=np.float64)

    T = T1 @ T2 @ T3
    T_inv = np.linalg.inv(T)

    for i in range(dst_h):
        for j in range(dst_w):
            dst_coord = np.array([j, i, 1.0], dtype=np.float64)
            src_coord = dst_coord @ T_inv
            v, w = src_coord[0], src_coord[1]
            dst[i, j] = bilinear_interpolate(src, v, w)
    return dst


def affine_trans_translation(src: np.ndarray, tx: float, ty: float):
    """
    手动实现平移变换
    tx: 水平平移，正数向右
    ty: 垂直平移，正数向下
    """
    h_src, w_src = src.shape[:2]
    if len(src.shape) ==3:
        dst = np.zeros((h_src, w_src,3), dtype=np.uint8)
    else:
        dst = np.zeros((h_src, w_src), dtype=np.uint8)

    T = np.array([
        [1, 0, 0],
        [0, 1, 0],
        [tx, ty, 1]
    ], dtype=np.float64)
    T_inv = np.linalg.inv(T)

    for i in range(h_src):
        for j in range(w_src):
            dst_coord = np.array([j, i, 1.0], dtype=np.float64)
            src_coord = dst_coord @ T_inv
            v, w = src_coord[0], src_coord[1]
            dst[i,j] = bilinear_interpolate(src, v, w)
    return dst


def api_rotate(src: np.ndarray, angle: float):
    """OpenCV API实现旋转"""
    h, w = src.shape[:2]
    center = (w/2, h/2)
    rot_mat = cv2.getRotationMatrix2D(center, angle, scale=1.0)
    dst = cv2.warpAffine(src, rot_mat, (w, h))
    return dst


def api_translate(src: np.ndarray, tx: int, ty: int):
    """OpenCV API实现平移"""
    h, w = src.shape[:2]
    trans_mat = np.float32([[1, 0, tx],
                            [0, 1, ty]])
    dst = cv2.warpAffine(src, trans_mat, (w, h))
    return dst


if __name__ == "__main__":
    img = cv2.imread("E:/document/project/datawhale-opencv-notes/image/lena.png")
    if img is None:
        print("图片读取失败，请修改图片路径")
    else:
        # API方式
        rot_api = api_rotate(img, 45)
        trans_api = api_translate(img, 20, 10)

        # 手动实现
        rot_self = affine_trans_rotate(img, 45)
        trans_self = affine_trans_translation(img, 20, 10)
# 0‑src         原图（原始 Lena，没有做任何几何变换）
# 1‑api_rotate45 OpenCV接口：图像旋转45°
# 2‑api_translate OpenCV接口：图像平移（向右20，向下10）
# 3‑self_rotate45 自己手写实现：旋转45°（反向映射+双线性插值）
# 4‑self_translate 自己手写实现：平移（向右20，向下10）

        cv2.imshow("01src", img)
        cv2.imshow("02api_rotate45", rot_api)
        cv2.imshow("03api_translate", trans_api)
        cv2.imshow("04self_rotate45", rot_self)
        cv2.imshow("05self_translate", trans_self)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
