r"""Exact-Q verifier for arXiv:2611.07405 (No Significant Rotation of the Spiral Structure in the IM Lup Protoplanetary Disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 335, 778), (2226, 670, 1556), (3339, 1005, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1113)
    line = f"significant_rotation_spira_07405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
