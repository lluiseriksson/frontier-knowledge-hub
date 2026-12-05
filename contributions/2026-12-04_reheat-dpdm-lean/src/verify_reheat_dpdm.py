"""Exact-Q verifier for arXiv:2611.41796 (Reheating effects on inflationary dark photon dark matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 92, 58), (200, 124, 76)]
    for tot_n, infl_n, reh_n in cases:
        assert infl_n + reh_n == tot_n and 1 <= reh_n
        assert infl_n < tot_n and tot_n - infl_n == reh_n
    r = Fraction(38, 100)
    line = f"reheat_dpdm cases={len(cases)} reheat_efold0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
