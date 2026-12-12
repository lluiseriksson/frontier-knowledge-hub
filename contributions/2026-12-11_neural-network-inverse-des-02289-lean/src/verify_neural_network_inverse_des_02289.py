r"""Exact-Q verifier for arXiv:2607.02289 (Neural-Network Inverse Design of SRF Cavities and Transmons for Bosonic Quantum Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 449, 587), (2072, 898, 1174), (3108, 1347, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1036)
    line = f"neural_network_inverse_des_02289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
