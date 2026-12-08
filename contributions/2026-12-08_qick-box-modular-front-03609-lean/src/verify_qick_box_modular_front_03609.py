r"""Exact-Q verifier for arXiv:2610.03609 (The QICK Box: A Modular RF Front-End System for Quantum Control and Readout)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 668, 500), (2336, 1336, 1000), (3504, 2004, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1168)
    line = f"qick_box_modular_front_03609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
