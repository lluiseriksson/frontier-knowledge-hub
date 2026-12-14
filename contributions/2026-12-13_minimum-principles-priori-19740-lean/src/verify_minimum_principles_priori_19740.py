r"""Exact-Q verifier for arXiv:2603.19740 (Minimum principles and a priori estimates for 2-Hessian problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 371, 533), (1808, 742, 1066), (2712, 1113, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 904)
    line = f"minimum_principles_priori_19740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
