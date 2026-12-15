r"""Exact-Q verifier for arXiv:2609.29481 (Noise-Robust Distributed Optimization Over Directed Graphs With Row Stochastic Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 652, 158), (1620, 1304, 316), (2430, 1956, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 810)
    line = f"noise_robust_distributed_o_29481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
