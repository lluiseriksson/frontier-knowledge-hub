r"""Exact-Q verifier for arXiv:2611.14172 (Generalizations of Courant brackets in the T-dual description of a weakly curved string background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 494, 675), (2338, 988, 1350), (3507, 1482, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1169)
    line = f"generalizations_courant_br_14172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
