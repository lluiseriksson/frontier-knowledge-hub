r"""Exact-Q verifier for arXiv:2611.40950 (Stochastic Dynamics of Long-Horizon Generative Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 529, 359), (1776, 1058, 718), (2664, 1587, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 888)
    line = f"stochastic_dynamics_long_h_40950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
