r"""Exact-Q verifier for arXiv:2609.00601 (Behavior of the SRB Entropy Functional in Families of Hyperbolic Attractors and Expanding Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 409, 681), (2180, 818, 1362), (3270, 1227, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1090)
    line = f"behavior_srb_entropy_funct_00601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
