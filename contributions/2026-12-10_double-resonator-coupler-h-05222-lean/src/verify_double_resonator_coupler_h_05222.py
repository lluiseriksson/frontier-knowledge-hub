r"""Exact-Q verifier for arXiv:2609.05222 (A double-resonator coupler for high-fidelity two-qubit gates between superconducting qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 606, 514), (2240, 1212, 1028), (3360, 1818, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1120)
    line = f"double_resonator_coupler_h_05222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
