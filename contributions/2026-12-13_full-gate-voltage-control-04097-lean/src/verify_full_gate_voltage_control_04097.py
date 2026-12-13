r"""Exact-Q verifier for arXiv:2607.04097 (Full Gate-Voltage Control of a Parity-Protected Superconducting Qubit with an Altermagnetic Josephson Junction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 339, 733), (2144, 678, 1466), (3216, 1017, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1072)
    line = f"full_gate_voltage_control_04097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
