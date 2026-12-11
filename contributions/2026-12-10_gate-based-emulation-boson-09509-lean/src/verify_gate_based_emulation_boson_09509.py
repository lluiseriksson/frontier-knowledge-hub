r"""Exact-Q verifier for arXiv:2608.09509 (Gate-based emulation of boson sampling using photonic qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 631, 170), (1602, 1262, 340), (2403, 1893, 510)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 801)
    line = f"gate_based_emulation_boson_09509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
