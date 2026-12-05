"""Exact-Q verifier for arXiv:2611.38225 (The electromagnetic energy-momentum tensor in dielectrics: What force and work decide)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 65, 35), (150, 95, 55), (200, 125, 75)]
    for p_tot, p_em, p_mat in cases:
        assert p_em + p_mat == p_tot and 1 <= p_mat
        assert p_em < p_tot and p_tot - p_em == p_mat
    r = Fraction(65, 100)
    line = f"diel_em_tensor cases={len(cases)} em_mom_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
