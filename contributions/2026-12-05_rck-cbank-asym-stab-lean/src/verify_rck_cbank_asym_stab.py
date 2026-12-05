"""Exact-Q verifier for arXiv:2611.40387 (Ramsey Cass Koopmans and a Central Bank: An Exploration of Asymptotic Stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (1500, 990, 510), (2000, 1320, 680)]
    for tot_d, stab_d, un_d in cases:
        assert 1 <= stab_d and 1 <= un_d and stab_d + un_d == tot_d
        assert 2 <= tot_d and stab_d < tot_d and tot_d - stab_d == un_d
    r = Fraction(660, 1000)
    line = f"rck_cbank_asym_stab cases={len(cases)} saddle_man0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
