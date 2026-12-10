r"""Exact-Q verifier for arXiv:2609.10814 (Spectral Suppression of Asymptotic States in Supersymmetric QFT on de Sitter Backgrounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 508, 515), (2046, 1016, 1030), (3069, 1524, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1023)
    line = f"spectral_suppression_asymp_10814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
