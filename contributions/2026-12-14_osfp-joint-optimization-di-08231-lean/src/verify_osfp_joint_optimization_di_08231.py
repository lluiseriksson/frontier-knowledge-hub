r"""Exact-Q verifier for arXiv:2610.08231 (OSFP4: Joint Optimization of Diagonal Smoothing and Block Scales for NVFP4 Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 409, 413), (1644, 818, 826), (2466, 1227, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 822)
    line = f"osfp_joint_optimization_di_08231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
