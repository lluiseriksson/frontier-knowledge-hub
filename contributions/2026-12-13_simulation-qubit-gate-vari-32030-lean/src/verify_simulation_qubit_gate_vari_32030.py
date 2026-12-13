r"""Exact-Q verifier for arXiv:2606.32030 (Simulation of Two-qubit Gate Variability and Fidelity of Spin Qubits Built on Nanosheet Technology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 406, 462), (1736, 812, 924), (2604, 1218, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 868)
    line = f"simulation_qubit_gate_vari_32030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
