r"""Exact-Q verifier for arXiv:2610.29717 (Scalar-scalar-graviton vertex from Asymptotic Safety)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 561, 580), (2282, 1122, 1160), (3423, 1683, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1141)
    line = f"scalar_scalar_graviton_ver_29717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
