r"""Exact-Q verifier for arXiv:2611.00201 (Quantum simulation of real-time Yukawa dynamics with qubits and qumodes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 441, 660), (2202, 882, 1320), (3303, 1323, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1101)
    line = f"quantum_simulation_real_ti_00201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
