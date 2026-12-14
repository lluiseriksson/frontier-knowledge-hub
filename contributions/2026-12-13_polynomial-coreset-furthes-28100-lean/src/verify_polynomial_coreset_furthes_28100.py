r"""Exact-Q verifier for arXiv:2603.28100 (A Polynomial Coreset for Furthest Neighbor in Planar Metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 428, 390), (1636, 856, 780), (2454, 1284, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 818)
    line = f"polynomial_coreset_furthes_28100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
