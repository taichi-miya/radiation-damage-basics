"""第Ⅰ部「阻止能」の数値例：ZBL の換算エネルギーと核的阻止能、LSS の電子的阻止能（Was 2007, Eq. 1.149-1.151, 1.170-1.171）。"""
import math


def eps(z1, z2, m1, m2, e_kev):
    return 32.53 * m2 * e_kev / (z1 * z2 * (m1 + m2) * (z1**0.23 + z2**0.23))


def sn_zbl(z1, z2, m1, m2, e_kev):
    e = eps(z1, z2, m1, m2, e_kev)
    sn_red = 0.5 * math.log(1 + 1.1383 * e) / (e + 0.01321 * e**0.21226 + 0.19593 * e**0.5)
    return 8.462e-15 * z1 * z2 * m1 * sn_red / ((m1 + m2) * (z1**0.23 + z2**0.23))  # eV cm2/atom


def se_lss(z1, z2, m1, e_kev):
    k = 3.83 * z1 ** (7 / 6) * z2 / (m1**0.5 * (z1 ** (2 / 3) + z2 ** (2 / 3)) ** 1.5)
    return k * e_kev**0.5 * 1e-15


if __name__ == "__main__":
    for name, z1, m1, z2, m2 in [("Si->Si", 14, 28.09, 14, 28.09), ("Fe->Fe", 26, 55.85, 26, 55.85), ("He->Si", 2, 4.003, 14, 28.09), ("Au->Si", 79, 197.0, 14, 28.09)]:
        e1 = 1 / eps(z1, z2, m1, m2, 1)
        cross = next((e for e in [x * 0.1 for x in range(1, 100000)] if se_lss(z1, z2, m1, e) > sn_zbl(z1, z2, m1, m2, e)), None)
        print(f"{name}: eps=1 at {e1:.1f} keV; Sn=Se(LSS) near {cross} keV")
