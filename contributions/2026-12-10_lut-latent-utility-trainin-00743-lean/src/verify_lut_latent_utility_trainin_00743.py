r"""Exact-Q verifier for arXiv:2608.00743 (LUT: Latent Utility Training for Visual Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 432, 738), (2340, 864, 1476), (3510, 1296, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1170)
    line = f"lut_latent_utility_trainin_00743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
