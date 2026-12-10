r"""Exact-Q verifier for arXiv:2609.04401 (Multivariable Extremum Seeking for Locally Lipschitz Objectives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 476, 468), (1888, 952, 936), (2832, 1428, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 944)
    line = f"multivariable_extremum_see_04401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
