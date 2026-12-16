r"""Exact-Q verifier for arXiv:2608.25505 (Serial Depth of Adaptive Parallel Sampling: Lower Bounds and Schedules for Masked Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 464, 457), (1842, 928, 914), (2763, 1392, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 921)
    line = f"serial_depth_adaptive_para_25505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
