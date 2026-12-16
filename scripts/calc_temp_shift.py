"""第Ⅰ部「照射の場と条件」：温度シフト（Was 2007, Eq. 8.158 と 8.162）の数値例。"""
import math

K = 8.617e-5  # eV/K


def shift(t1_c, r, e):
    t1 = t1_c + 273.15
    a = K * t1 / e * math.log(r)
    return t1_c + K * t1**2 / e * math.log(r) / (1 - a)


if __name__ == "__main__":
    em, ef, t1, k01 = 1.3, 1.9, 288, 4.5e-8
    for name, k02 in [("proton", 7.0e-6), ("Ni ion", 1e-3)]:
        r = k02 / k01
        print(f"{name}: Ns invariant (8.158) {shift(t1, r, em):.0f} C, swelling invariant (8.162) {shift(t1, r, em + 2 * ef):.0f} C")
