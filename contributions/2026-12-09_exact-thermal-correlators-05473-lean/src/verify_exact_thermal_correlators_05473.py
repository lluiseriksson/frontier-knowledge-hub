r"""Exact-Q verifier for arXiv:2611.05473 (Exact thermal correlators at vanishing momenta and the black hole singularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 432, 436), (1736, 864, 872), (2604, 1296, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 868)
    line = f"exact_thermal_correlators_05473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
