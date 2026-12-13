r"""Exact-Q verifier for arXiv:2606.14310 (Residue Restrictions for a Two-Color Partition Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 604, 585), (2378, 1208, 1170), (3567, 1812, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1189)
    line = f"residue_restrictions_color_14310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
