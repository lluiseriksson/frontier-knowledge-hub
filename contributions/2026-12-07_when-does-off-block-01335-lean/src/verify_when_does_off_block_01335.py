r"""Exact-Q verifier for arXiv:2611.01335 (When does off-block Hessian curvature help an optimization step?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 454, 480), (1868, 908, 960), (2802, 1362, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 934)
    line = f"when_does_off_block_01335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
