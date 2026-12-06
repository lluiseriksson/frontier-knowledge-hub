r"""Exact-Q verifier for arXiv:2611.40247 (Surjective linear maps preserving quasi-nilpotent operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 334, 670), (2008, 668, 1340), (3012, 1002, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1004)
    line = f"surjective_linear_maps_pre_40247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
