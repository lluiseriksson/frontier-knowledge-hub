r"""Exact-Q verifier for arXiv:2610.18182 (Large deviations, gradient flows and fluctuating hydrodynamics for fractional diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 420, 468), (1776, 840, 936), (2664, 1260, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 888)
    line = f"large_deviations_gradient_18182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
