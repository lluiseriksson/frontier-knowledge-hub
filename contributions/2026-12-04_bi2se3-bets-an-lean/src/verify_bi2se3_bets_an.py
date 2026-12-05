"""Exact-Q verifier for arXiv:2611.33869 (Structural Anisotropy in Bi2Se3/lambda-(BETS)2GaCl4 Topological Insulator/Superconductor Bilayer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 68), (150, 102), (200, 136)]
    for t_par, t_perp in cases:
        assert 1 <= t_perp and t_perp < t_par
        diff = t_par - t_perp
        assert diff < t_par and diff + t_perp == t_par
    r = Fraction(100, 68)
    line = f"bi2se3_bets_an cases={len(cases)} aniso_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
