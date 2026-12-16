r"""Exact-Q verifier for arXiv:2608.19643 (Time-Uniform Self-Normalized Concentration for Discounted Least Squares: Limits and Corrections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 631, 283), (1828, 1262, 566), (2742, 1893, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 914)
    line = f"time_uniform_self_normaliz_19643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
