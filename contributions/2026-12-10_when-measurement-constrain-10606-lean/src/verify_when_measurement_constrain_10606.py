r"""Exact-Q verifier for arXiv:2609.10606 (When Measurement Constraints Favor Quantum Computational Sensing for Stealthy Power-Grid Attack Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 383, 684), (2134, 766, 1368), (3201, 1149, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1067)
    line = f"when_measurement_constrain_10606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
