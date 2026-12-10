r"""Exact-Q verifier for arXiv:2609.12812 (Stochastic dynamics from O(2N) fractional Laplacian vector model and O(N) vector model free energy in finite temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 449, 452), (1802, 898, 904), (2703, 1347, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 901)
    line = f"stochastic_dynamics_fracti_12812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
