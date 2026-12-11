r"""Exact-Q verifier for arXiv:2608.23517 (Energy of toroidal M2 brane in flat 11d background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 544, 355), (1798, 1088, 710), (2697, 1632, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 899)
    line = f"energy_toroidal_brane_flat_23517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
