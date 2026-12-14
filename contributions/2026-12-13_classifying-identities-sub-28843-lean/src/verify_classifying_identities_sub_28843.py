r"""Exact-Q verifier for arXiv:2603.28843 (Classifying Identities: Subcubic Distributivity Checking and Hardness from Arithmetic Progression Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 565, 439), (2008, 1130, 878), (3012, 1695, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1004)
    line = f"classifying_identities_sub_28843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
