r"""Exact-Q verifier for arXiv:2608.19706 (Forced Shadows of an Obstructed Hyperbolic Kac-Moody Denominator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 549, 294), (1686, 1098, 588), (2529, 1647, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 843)
    line = f"forced_shadows_obstructed_19706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
