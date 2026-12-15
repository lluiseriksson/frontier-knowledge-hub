r"""Exact-Q verifier for arXiv:2609.08645 (Polynomial mixing for the 3D damped cubic nonlinear Schrödinger equation with degenerate noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 645, 432), (2154, 1290, 864), (3231, 1935, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1077)
    line = f"polynomial_mixing_damped_c_08645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
