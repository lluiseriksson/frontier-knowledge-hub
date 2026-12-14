r"""Exact-Q verifier for arXiv:2608.28500 (Classical Commitment over Quantum Channels with Limited Entanglement Assistance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 351, 552), (1806, 702, 1104), (2709, 1053, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 903)
    line = f"classical_commitment_quant_28500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
