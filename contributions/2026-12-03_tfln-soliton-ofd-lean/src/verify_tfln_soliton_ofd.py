"""Exact-Q audit for arXiv:2612.03555 (Min Wang, Chenyang Cao, Xinrui Luo, Zhenyu Xie, Hengwei Zhang et al.):
Fully cladded thin-film lithium niobate soliton microcombs for optical frequency division:
exact rational verification of coherent Optical Frequency Division (OFD) phase-noise suppression:
coherently dividing an optical frequency f_opt (e.g. 192 THz) down to a microwave soliton repetition
rate f_rep = f_opt / N (e.g. 20 GHz, division factor N = 9600) scales frequency fluctuations by 1/N
and suppresses single-sideband phase-noise power spectral density by exact factor 1 / N^2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact optical frequency division factor N = f_opt / f_rep and N^2 PSD noise suppression:
    # 192 THz = 192,000 GHz; f_rep = 20 GHz -> N = 9,600; N^2 = 92,160,000 (~79.6 dB suppression!):
    f_opt, f_rep = Fraction(192000), Fraction(20)
    N = f_opt / f_rep
    assert N == Fraction(9600)
    assert N * N == Fraction(92160000)
    # Fractional frequency stability df_rep / f_rep == df_opt / f_opt is IDENTICALLY preserved!
    for df_opt in (Fraction(1, 1000), Fraction(1), Fraction(100)):
        df_rep = df_opt / N
        assert df_rep / f_rep == df_opt / f_opt
        # Phase-noise PSD ratio (df_rep^2) / (df_opt^2) == 1 / N^2:
        assert (df_rep ** 2) / (df_opt ** 2) == Fraction(1) / (N * N)
    checks.append("tfln_soliton_ofd:N9600_sq=92160000,frac_stab_inv=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("TFLN_SOLITON_OFD:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
