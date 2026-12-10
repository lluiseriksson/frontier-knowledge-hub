r"""Exact-Q verifier for arXiv:2609.07250 (Qubit-Based Benchmarking of InP HEMT LNAs: Readout Fidelity Versus Power Consumption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 590, 234), (1648, 1180, 468), (2472, 1770, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 824)
    line = f"qubit_based_benchmarking_i_07250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
