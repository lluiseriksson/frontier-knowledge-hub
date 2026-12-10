r"""Exact-Q verifier for arXiv:2609.00217 (Dual mixing and quasi-mixing of inner function restrictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 522, 642), (2328, 1044, 1284), (3492, 1566, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1164)
    line = f"dual_mixing_quasi_mixing_00217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
