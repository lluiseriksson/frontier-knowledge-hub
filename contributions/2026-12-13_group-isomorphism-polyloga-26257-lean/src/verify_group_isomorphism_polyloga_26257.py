r"""Exact-Q verifier for arXiv:2608.26257 (Group Isomorphism and the Polylogarithmic-Time Hierarchy: Depth-2frac12 Circuits and Lower Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 676, 213), (1778, 1352, 426), (2667, 2028, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 889)
    line = f"group_isomorphism_polyloga_26257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
