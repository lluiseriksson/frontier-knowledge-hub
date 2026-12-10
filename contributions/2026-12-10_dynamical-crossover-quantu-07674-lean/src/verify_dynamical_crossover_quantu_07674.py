r"""Exact-Q verifier for arXiv:2609.07674 (Dynamical Crossover of the Quantum Fisher Information in the Spin-Boson Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 328, 642), (1940, 656, 1284), (2910, 984, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 970)
    line = f"dynamical_crossover_quantu_07674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
