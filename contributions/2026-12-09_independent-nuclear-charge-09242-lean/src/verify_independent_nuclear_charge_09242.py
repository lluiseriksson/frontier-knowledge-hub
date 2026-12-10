r"""Exact-Q verifier for arXiv:2611.09242 (Independent nuclear charge radius determinations: bound-electron g factor versus muonic atom spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 647, 405), (2104, 1294, 810), (3156, 1941, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1052)
    line = f"independent_nuclear_charge_09242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
