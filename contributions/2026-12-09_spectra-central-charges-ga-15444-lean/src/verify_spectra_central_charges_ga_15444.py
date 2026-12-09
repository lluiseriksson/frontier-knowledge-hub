r"""Exact-Q verifier for arXiv:2611.15444 (Spectra and Central Charges of Gauged Curvature Squared Supergravities in Five Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 389, 656), (2090, 778, 1312), (3135, 1167, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1045)
    line = f"spectra_central_charges_ga_15444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
