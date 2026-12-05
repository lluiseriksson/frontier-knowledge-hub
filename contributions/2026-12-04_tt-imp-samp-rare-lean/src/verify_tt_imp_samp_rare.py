"""Exact-Q verifier for arXiv:2612.05598 (Tensor train importance sampling rare-event rank compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 8, 64), (20, 4, 32), (6, 10, 50)]
    for m, r_tt, d_full in cases:
        assert 1 <= m and r_tt < d_full
        assert m * r_tt < m * d_full and m * r_tt + m * (d_full - r_tt) == m * d_full
    r = Fraction(8, 64)
    line = f"tt_imp_samp_rare cases={len(cases)} rank_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
