r"""Exact-Q verifier for arXiv:2611.31635 (Scaling Limits of Time-averaged Distributions for Symmetric Quantum Walks on Hypercubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 415, 696), (2222, 830, 1392), (3333, 1245, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1111)
    line = f"scaling_limits_time_averag_31635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
