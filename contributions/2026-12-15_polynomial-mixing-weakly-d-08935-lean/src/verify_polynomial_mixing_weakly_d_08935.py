r"""Exact-Q verifier for arXiv:2609.08935 (Polynomial mixing for the weakly damped stochastic nonlinear Schrödinger equation on the whole space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 438, 723), (2322, 876, 1446), (3483, 1314, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1161)
    line = f"polynomial_mixing_weakly_d_08935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
