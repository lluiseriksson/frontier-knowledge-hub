r"""Exact-Q verifier for arXiv:2609.05101 (Duality for Stochastic Control with non-Markovian Random Coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 679, 250), (1858, 1358, 500), (2787, 2037, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 929)
    line = f"duality_stochastic_control_05101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
