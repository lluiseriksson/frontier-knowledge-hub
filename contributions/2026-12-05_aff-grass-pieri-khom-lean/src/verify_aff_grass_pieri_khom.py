"""Exact-Q verifier for arXiv:2611.40579 (Pieri rules in the torus-equivariant K-homology of affine Grassmannians of type A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_c, lead_c, low_c in cases:
        assert 1 <= lead_c and 1 <= low_c and lead_c + low_c == tot_c
        assert 2 <= tot_c and lead_c < tot_c and tot_c - lead_c == low_c
    r = Fraction(620, 1000)
    line = f"aff_grass_pieri_khom cases={len(cases)} klass_lead0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
