"""第Ⅰ部「放射線と物質の相互作用」の数値例を計算する。
二体弾性衝突の最大エネルギー移行と、電子線ではじき出しが起こる最小の電子エネルギー。"""
import math

ME_C2 = 0.51099895  # MeV
U_C2 = 931.494  # MeV

MASS = {"H": 1.008, "C": 12.011, "O": 15.999, "Si": 28.086, "Al": 26.982, "Fe": 55.845, "Ni": 58.693, "Zr": 91.224, "W": 183.84, "U": 238.03, "Xe": 131.29, "n": 1.00866}


def gamma(m1, m2):
    return 4 * m1 * m2 / (m1 + m2) ** 2


def tmax_electron(e_mev, m_u):
    """相対論的電子の最大移行エネルギー [eV]"""
    return 2 * e_mev * (e_mev + 2 * ME_C2) / (m_u * U_C2) * 1e6


def e_threshold(ed_ev, m_u):
    """T_max = E_d となる電子のエネルギー [MeV]"""
    k = ed_ev * 1e-6 * m_u * U_C2 / 2
    return (-2 * ME_C2 + math.sqrt(4 * ME_C2**2 + 4 * k)) / 2


if __name__ == "__main__":
    print("中性子 1 MeV: gamma, Tmax, 平均T(等方)")
    for el in ["H", "C", "O", "Si", "Fe", "U"]:
        g = gamma(MASS["n"], MASS[el])
        print(f"  {el:2s} gamma={g:.3f} Tmax={g*1000:.0f} keV  Tavg={g*500:.0f} keV")
    print("Xe 100 keV -> Fe:", round(gamma(MASS["Xe"], MASS["Fe"]), 3))
    print("電子 100 keV の Tmax [eV]:")
    for el in ["C", "O", "Si", "Fe"]:
        print(f"  {el}: {tmax_electron(0.1, MASS[el]):.1f}")
    print("電子のしきい値 [keV] (E_d):")
    for el, ed in [("C", 21), ("Si", 35), ("Fe", 40), ("Al", 25), ("O", 50)]:
        print(f"  {el} (E_d={ed} eV): {e_threshold(ed, MASS[el])*1000:.0f} keV")
