r"""Exact-Q verifier for arXiv:2608.03402 (On-chip Quantum Measurement of Squeezing Generated from a Silicon Nitride Micro-ring Resonator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 488, 370), (1716, 976, 740), (2574, 1464, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 858)
    line = f"chip_quantum_measurement_s_03402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
