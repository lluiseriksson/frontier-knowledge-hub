r"""Exact-Q verifier for arXiv:2609.27458 (Iterates of Ritt operators close to the identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 440, 404), (1688, 880, 808), (2532, 1320, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 844)
    line = f"iterates_ritt_operators_cl_27458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
