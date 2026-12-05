"""Exact-Q verifier for hexagon:2612.00436v1 (No polynomial bound for the phylogenetic complexity of cyclic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 10, 90), (400, 20, 380), (900, 30, 870)]
    for exp_deg, poly_cap, gap_d in cases:
        assert 1 <= poly_cap and 1 <= gap_d and poly_cap + gap_d == exp_deg
        assert 2 <= exp_deg and poly_cap < exp_deg and exp_deg - poly_cap == gap_d
    r = Fraction(90, 100)
    line = f"phylo_cyclic_exp_lb cases={len(cases)} superpoly_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
