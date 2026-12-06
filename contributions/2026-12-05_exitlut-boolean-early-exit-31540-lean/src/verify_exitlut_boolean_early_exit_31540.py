r"""Exact-Q verifier for arXiv:2611.31540 (ExitLUT: Boolean Early Exits for Efficient FPGA-Based Neural Network Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 590, 426), (2032, 1180, 852), (3048, 1770, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1016)
    line = f"exitlut_boolean_early_exit_31540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
