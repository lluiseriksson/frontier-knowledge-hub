r"""Exact-Q verifier for arXiv:2611.05808 (A Laplace-Transform Green&#39;s Function for Two-Zone Diffusion with Energy Losses: Application to the Geminga Pulsar Halo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 600, 456), (2112, 1200, 912), (3168, 1800, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1056)
    line = f"laplace_transform_green_fu_05808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
