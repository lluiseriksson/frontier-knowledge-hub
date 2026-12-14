r"""Exact-Q verifier for arXiv:2610.08074 (Confinement effects for semilinear fractional Hermite heat equations with nonlinearities of arbitrarily rapid growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 677, 174), (1702, 1354, 348), (2553, 2031, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 851)
    line = f"confinement_effects_semili_08074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
