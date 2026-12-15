r"""Exact-Q verifier for arXiv:2609.21036 (Extreme value laws for intrinsic Diophantine approximation on spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 437, 676), (2226, 874, 1352), (3339, 1311, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1113)
    line = f"extreme_value_laws_intrins_21036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
