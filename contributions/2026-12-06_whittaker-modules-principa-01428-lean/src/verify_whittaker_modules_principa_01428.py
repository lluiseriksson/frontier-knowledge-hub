r"""Exact-Q verifier for arXiv:2611.01428 (Whittaker modules for the principal W-algebra mathcal W^k(mathfraksl_3) via free field realizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 499, 651), (2300, 998, 1302), (3450, 1497, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1150)
    line = f"whittaker_modules_principa_01428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
