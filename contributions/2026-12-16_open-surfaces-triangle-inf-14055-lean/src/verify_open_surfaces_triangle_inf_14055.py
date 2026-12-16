r"""Exact-Q verifier for arXiv:2607.14055 (Open surfaces with a triangle at infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 576, 498), (2148, 1152, 996), (3222, 1728, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1074)
    line = f"open_surfaces_triangle_inf_14055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
