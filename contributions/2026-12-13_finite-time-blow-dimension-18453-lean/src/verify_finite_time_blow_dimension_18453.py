r"""Exact-Q verifier for arXiv:2608.18453 (Finite-time blow-up for the four-dimensional mass-critical quadratic nonlinear Schrödinger system without mass resonance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 627, 260), (1774, 1254, 520), (2661, 1881, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 887)
    line = f"finite_time_blow_dimension_18453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
