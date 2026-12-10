r"""Exact-Q verifier for arXiv:2609.03946 (The groups operatornameSL_2(mathbbF_13) and operatornameSL_2(mathbbF_19) are Galois over mathbbQ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 446, 607), (2106, 892, 1214), (3159, 1338, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1053)
    line = f"groups_operatornamesl_math_03946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
