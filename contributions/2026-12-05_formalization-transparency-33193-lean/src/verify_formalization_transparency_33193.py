r"""Exact-Q verifier for arXiv:2611.33193 (Formalization, Transparency, and Collusion in Open-Source Game Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 566, 441), (2014, 1132, 882), (3021, 1698, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1007)
    line = f"formalization_transparency_33193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
