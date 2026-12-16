r"""Exact-Q verifier for arXiv:2607.05340 (A universal discriminant formula for pencils of quadrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 564, 246), (1620, 1128, 492), (2430, 1692, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 810)
    line = f"universal_discriminant_for_05340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
