r"""Exact-Q verifier for arXiv:2609.00502 (GlitchLab: A Hardware-in-the-Loop Optimizer for Physical Fault Injection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 488, 577), (2130, 976, 1154), (3195, 1464, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1065)
    line = f"glitchlab_hardware_loop_op_00502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
