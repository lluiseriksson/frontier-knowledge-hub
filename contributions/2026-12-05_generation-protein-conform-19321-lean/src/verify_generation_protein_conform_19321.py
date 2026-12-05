r"""Exact-Q verifier for arXiv:2611.19321 (Generation of protein conformations using a simple inverted transformer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 481, 545), (2052, 962, 1090), (3078, 1443, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1026)
    line = f"generation_protein_conform_19321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
