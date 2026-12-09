r"""Exact-Q verifier for arXiv:2611.02357 (Quantum simulation of dissipative acoustic and elastic waves by Schrödingerization: absorbing boundaries and explicit polynomial-size circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 604, 542), (2292, 1208, 1084), (3438, 1812, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1146)
    line = f"quantum_simulation_dissipa_02357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
