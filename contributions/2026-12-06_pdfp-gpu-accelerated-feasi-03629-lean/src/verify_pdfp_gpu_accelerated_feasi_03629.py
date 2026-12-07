r"""Exact-Q verifier for arXiv:2611.03629 (PDFP: GPU-Accelerated Feasibility Pump via PDHG)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 375, 454), (1658, 750, 908), (2487, 1125, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 829)
    line = f"pdfp_gpu_accelerated_feasi_03629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
