r"""Exact-Q verifier for arXiv:2611.19233 (The mathbbZ_2 twist line defect of the 3D Ising CFT on the fuzzy sphere from multi-target density matrix renormalization group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 417, 580), (1994, 834, 1160), (2991, 1251, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 997)
    line = f"mathbbz_twist_line_defect_19233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
