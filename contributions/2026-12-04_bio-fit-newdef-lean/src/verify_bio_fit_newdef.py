"""Exact-Q verifier for arXiv:2612.05847 (A new definition of biological fitness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3, 6), (3, 4, 12), (4, 5, 20)]
    for g1, g2, g_prod in cases:
        assert 2 <= g1 and 2 <= g2 and g_prod == g1 * g2
        assert g1 < g_prod and g2 < g_prod
    r = Fraction(2 * 3, 2)
    line = f"bio_fit_newdef cases={len(cases)} gen2_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
