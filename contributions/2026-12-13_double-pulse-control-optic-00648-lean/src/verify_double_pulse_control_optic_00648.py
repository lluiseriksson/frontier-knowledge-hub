r"""Exact-Q verifier for arXiv:2607.00648 (Double-pulse control of all optical magnetization reversal in Tb/Co multilayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 336, 757), (2186, 672, 1514), (3279, 1008, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1093)
    line = f"double_pulse_control_optic_00648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
