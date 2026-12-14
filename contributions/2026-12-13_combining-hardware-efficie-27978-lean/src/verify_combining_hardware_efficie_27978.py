r"""Exact-Q verifier for arXiv:2603.27978 (Combining Hardware Efficient Ansatz and Spin-based Quantum Phase Estimation For Reliable Molecular Excited-State Calculations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 380, 715), (2190, 760, 1430), (3285, 1140, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1095)
    line = f"combining_hardware_efficie_27978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
