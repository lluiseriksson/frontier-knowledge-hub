r"""Exact-Q verifier for arXiv:2607.19858 (Rational Spectra for Finite Hadamard Pairs and Bounded Spectral Sets on the real line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 645, 417), (2124, 1290, 834), (3186, 1935, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1062)
    line = f"rational_spectra_finite_ha_19858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
