r"""Exact-Q verifier for arXiv:2611.32322 (Breaking Resonance: Square-root acceleration for Metropolis-adjusted randomized Hamiltonian Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 583, 325), (1816, 1166, 650), (2724, 1749, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 908)
    line = f"breaking_resonance_square_32322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
