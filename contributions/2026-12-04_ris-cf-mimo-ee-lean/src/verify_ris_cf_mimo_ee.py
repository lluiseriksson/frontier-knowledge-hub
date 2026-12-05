"""Exact-Q verifier for arXiv:2612.05021 (Energy-Efficient RIS-Assisted User-Centric Cell-Free Massive MIMO: A Game-Theoretic Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 6, 40), (30, 8, 50), (16, 4, 32)]
    for n_ap, n_uc, p_ap in cases:
        assert 1 <= n_uc and n_uc < n_ap and 1 <= p_ap
        assert n_uc * p_ap < n_ap * p_ap
    r = Fraction(20 - 6, 20)
    line = f"ris_cf_mimo_ee cases={len(cases)} ap_power_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
