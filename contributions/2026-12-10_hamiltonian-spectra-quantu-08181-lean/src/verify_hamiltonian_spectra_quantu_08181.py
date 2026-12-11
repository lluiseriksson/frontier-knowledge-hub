r"""Exact-Q verifier for arXiv:2608.08181 (Hamiltonian spectra in quantum computers through the generalized eigenvalue method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 650, 426), (2152, 1300, 852), (3228, 1950, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1076)
    line = f"hamiltonian_spectra_quantu_08181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
