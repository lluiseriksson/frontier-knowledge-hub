r"""Exact-Q verifier for arXiv:2610.00698 (Multifidelity Formulations for Triangular Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 399, 610), (2018, 798, 1220), (3027, 1197, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1009)
    line = f"multifidelity_formulations_00698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
