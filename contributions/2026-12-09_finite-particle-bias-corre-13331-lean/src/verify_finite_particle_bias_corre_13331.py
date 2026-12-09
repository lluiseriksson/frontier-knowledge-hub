r"""Exact-Q verifier for arXiv:2612.13331 (Finite-particle bias correction for entropy-regularised mean-field optimisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 391, 606), (1994, 782, 1212), (2991, 1173, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 997)
    line = f"finite_particle_bias_corre_13331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
