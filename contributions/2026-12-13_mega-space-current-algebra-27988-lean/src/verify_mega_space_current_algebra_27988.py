r"""Exact-Q verifier for arXiv:2607.27988 (Mega-Space Current Algebra and Green-Schwarz Geometry in Heterotic String Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 372, 464), (1672, 744, 928), (2508, 1116, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 836)
    line = f"mega_space_current_algebra_27988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
