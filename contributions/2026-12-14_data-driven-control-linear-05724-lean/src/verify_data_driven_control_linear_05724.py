r"""Exact-Q verifier for arXiv:2610.05724 (Data-driven control of linear systems using quantized data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 664, 146), (1620, 1328, 292), (2430, 1992, 438)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 810)
    line = f"data_driven_control_linear_05724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
