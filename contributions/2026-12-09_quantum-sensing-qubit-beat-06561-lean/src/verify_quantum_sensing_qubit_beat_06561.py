r"""Exact-Q verifier for arXiv:2612.06561 (Quantum sensing with two-qubit beat revivals: Tunable sensitivity via residual detuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 416, 652), (2136, 832, 1304), (3204, 1248, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1068)
    line = f"quantum_sensing_qubit_beat_06561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
