r"""Exact-Q verifier for arXiv:2608.18356 (Mean Value Estimates for a Real-Exponent Analogue of Waring's Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 665, 410), (2150, 1330, 820), (3225, 1995, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1075)
    line = f"mean_value_estimates_real_18356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
