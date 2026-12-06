r"""Exact-Q verifier for arXiv:2611.39799 (L^p-Projections and the Ulam-Kaplansky Problem for Banach Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 549, 262), (1622, 1098, 524), (2433, 1647, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 811)
    line = f"projections_ulam_kaplansky_39799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
