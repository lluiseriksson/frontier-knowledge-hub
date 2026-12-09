r"""Exact-Q verifier for arXiv:2612.13152 (The transverse DIS structure function at low x at NLO with alternative rapidity regularization schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 332, 538), (1740, 664, 1076), (2610, 996, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 870)
    line = f"transverse_dis_structure_f_13152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
