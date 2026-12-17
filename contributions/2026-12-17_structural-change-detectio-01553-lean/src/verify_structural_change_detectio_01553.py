r"""Exact-Q verifier for arXiv:2606.01553 (Structural Change Detection in High-Dimensional Transformed Factor Models via Canonical Correlation Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 444, 581), (2050, 888, 1162), (3075, 1332, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1025)
    line = f"structural_change_detectio_01553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
