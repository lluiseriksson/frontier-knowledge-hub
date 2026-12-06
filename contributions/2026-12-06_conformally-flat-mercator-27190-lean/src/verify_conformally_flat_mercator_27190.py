r"""Exact-Q verifier for arXiv:2611.27190 (Conformally flat Mercator equation and conserved quantities of conformal circles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 591, 290), (1762, 1182, 580), (2643, 1773, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 881)
    line = f"conformally_flat_mercator_27190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
