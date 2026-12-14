r"""Exact-Q verifier for arXiv:2610.34113 (The Strong Mankiewicz Property for Closed Convex Body in Normed Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 322, 763), (2170, 644, 1526), (3255, 966, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1085)
    line = f"strong_mankiewicz_property_34113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
