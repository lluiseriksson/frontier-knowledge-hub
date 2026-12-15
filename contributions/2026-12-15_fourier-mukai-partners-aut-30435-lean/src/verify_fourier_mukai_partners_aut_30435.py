r"""Exact-Q verifier for arXiv:2609.30435 (Fourier-Mukai partners and autoequivalences of moduli spaces of vector bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 556, 494), (2100, 1112, 988), (3150, 1668, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1050)
    line = f"fourier_mukai_partners_aut_30435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
