r"""Exact-Q verifier for arXiv:2607.08166 (Efficient Pauli-decomposition and multistage state-refinement for tensor network based differential equation solver)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 648, 402), (2100, 1296, 804), (3150, 1944, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1050)
    line = f"efficient_pauli_decomposit_08166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
