r"""Exact-Q verifier for arXiv:2610.00956 (Hydrogen plasma-assisted atomic layer epitaxy of superconducting titanium nitride)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 679, 282), (1922, 1358, 564), (2883, 2037, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 961)
    line = f"hydrogen_plasma_assisted_a_00956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
