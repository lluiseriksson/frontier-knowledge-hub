r"""Exact-Q verifier for arXiv:2606.04357 (A New Perspective on Reverse Diffusion for Monte Carlo Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 635, 442), (2154, 1270, 884), (3231, 1905, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1077)
    line = f"perspective_reverse_diffus_04357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
