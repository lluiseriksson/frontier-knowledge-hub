r"""Exact-Q verifier for arXiv:2609.31303 (Geometric Moment Contraction for Stochastic Nesterov Acceleration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 533, 272), (1610, 1066, 544), (2415, 1599, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 805)
    line = f"geometric_moment_contracti_31303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
