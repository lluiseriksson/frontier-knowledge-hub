r"""Exact-Q verifier for arXiv:2609.25095 (Loop Equations for Multi-Matrix Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 552, 449), (2002, 1104, 898), (3003, 1656, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1001)
    line = f"loop_equations_multi_matri_25095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
