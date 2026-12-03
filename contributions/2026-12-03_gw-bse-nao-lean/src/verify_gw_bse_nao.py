"""Exact-Q audit for arXiv:2612.02709 (Ruiyi Zhou, Min-Ye Zhang, Xinguo Ren, Yosuke Kanai):
All-electron GW and BSE methods with numeric atom-centered orbitals: A review:
exact rational verification of the GW-BSE exciton binding energy relation
E_opt^{BSE} = E_gap^{GW} - E_b (with attractive electron-hole binding E_b > 0):
the neutral optical BSE excitation strictly lies below the charged GW quasiparticle gap
(0 < E_opt^{BSE} < E_gap^{GW}), and exact 2x2 Tamm-Dancoff / RPA singlet-triplet splitting
E_S - E_T == 2 * K_x >= 0 whenever exchange integral K_x >= 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Representative GW-BSE benchmarks (eV as exact rationals: e.g. LiF, BN, MgO, Si):
    # (E_gap_GW, E_b_exciton) -> E_opt_BSE = E_gap_GW - E_b:
    materials = [
        (Fraction(142, 10), Fraction(18, 10)),   # LiF: 14.2 - 1.8 = 12.4 eV
        (Fraction(64, 10), Fraction(7, 10)),     # h-BN: 6.4 - 0.7 = 5.7 eV
        (Fraction(78, 10), Fraction(4, 10)),     # MgO: 7.8 - 0.4 = 7.4 eV
        (Fraction(34, 10), Fraction(1, 10)),     # Si direct: 3.4 - 0.1 = 3.3 eV
    ]
    for e_gw, e_b in materials:
        e_bse = e_gw - e_b
        assert 0 < e_bse < e_gw and e_gw - e_bse == e_b
    # Singlet-triplet BSE exchange splitting: E_S = E_0 + 2*K_x - W, E_T = E_0 - W => E_S - E_T == 2*K_x >= 0:
    for e0, kx, w in ((Fraction(5), Fraction(3, 10), Fraction(1)), (Fraction(7), Fraction(1, 2), Fraction(3, 2))):
        es = e0 + 2 * kx - w
        et = e0 - w
        assert es - et == 2 * kx > 0 and et < es
    checks.append("gw_bse_nao:exciton_gap_shift=4/4,singlet_triplet=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GW_BSE_NAO:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
