import math
import hashlib
import secrets

# 配置参数
g = 9.8
m1, m2 = 1.0, 1.0
L1, L2 = 1.0, 1.0
dt = 0.01
ITER_COUNT = 200  # 固定迭代200次

def double_pendulum_step(t1, t2, dt1, dt2):
    num1 = -g * (2*m1 + m2) * math.sin(t1) - m2 * g * math.sin(t1 - 2*t2)
    num1 -= 2 * m2 * dt2**2 * L2 * math.sin(t1 - t2)
    den = L1 * (2*m1 + m2 - m2 * math.cos(2*t1 - 2*t2))
    d2t1 = num1 / den

    num2 = 2 * math.sin(t1 - t2)
    term = dt1**2 * L1 * (m1 + m2) + g*(m1+m2)*math.cos(t1)
    term += dt2**2 * L2 * m2 * math.cos(t1 - t2)
    num2 *= term
    d2t2 = num2 / (L2 * (2*m1 + m2 - m2 * math.cos(2*t1 - 2*t2)))

    new_dt1 = dt1 + d2t1 * dt
    new_dt2 = dt2 + d2t2 * dt
    new_t1 = t1 + new_dt1 * dt
    new_t2 = t2 + new_dt2 * dt
    return new_t1, new_t2, new_dt1, new_dt2

def generate_16digit_rand(deg1: float, deg2: float) -> str:
    """
    输入0.01~360度摆角，迭代200次双摆混沌，叠加系统真随机噪声，输出16位数字串
    :param deg1: 摆1初始角度(度)，范围0.01~360
    :param deg2: 摆2初始角度(度)，范围0.01~360
    :return: 16位纯数字随机字符串
    """
    # 范围校验
    if not (0.01 <= deg1 <= 360 and 0.01 <= deg2 <= 360):
        raise ValueError("角度必须在 0.01 ~ 360 之间")
    # 角度转弧度
    t1 = math.radians(deg1)
    t2 = math.radians(deg2)
    d_t1, d_t2 = 0.0, 0.0

    # 混沌迭代200轮
    for _ in range(ITER_COUNT):
        t1, t2, d_t1, d_t2 = double_pendulum_step(t1, t2, d_t1, d_t2)

    # 叠加系统硬件真随机噪声，消除完全确定性
    true_random_noise = secrets.token_hex(16)
    # 构造混合熵源字符串
    entropy = f"{t1:.18f},{t2:.18f},{d_t1:.18f},{d_t2:.18f}|noise:{true_random_noise}"
    # SHA256哈希压缩
    hash_bytes = hashlib.sha256(entropy.encode("utf-8")).digest()
    big_int = int.from_bytes(hash_bytes, byteorder="big")
    # 取模得到16位数字，不足补前导0
    sixteen_digit = f"{big_int % (10 ** 16):016d}"
    return sixteen_digit

if __name__ == "__main__":
    # 用户交互输入
    try:
        print("=== 双摆混沌混合真随机16位生成器 ===")
        angle1_deg = float(input("请输入第一层摆初始角度(0.01~360度)："))
        angle2_deg = float(input("请输入第二层摆初始角度(0.01~360度)："))
        result = generate_16digit_rand(angle1_deg, angle2_deg)
        # 转换弧度用于打印展示
        rad1 = math.radians(angle1_deg)
        rad2 = math.radians(angle2_deg)
        print(f"\n初始摆角 θ1={rad1:.3f} rad , θ2={rad2:.3f} rad")
        print(f"生成16位随机数：{result}")
    except ValueError as e:
        print(f"输入错误：{e}")