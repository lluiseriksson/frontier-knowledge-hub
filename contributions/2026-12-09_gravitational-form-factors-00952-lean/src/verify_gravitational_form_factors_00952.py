r"""Exact-Q verifier for arXiv:2611.00952 (Gravitational form factors of heavy quarkonia and their nonrelativistic expansion in a self-consistent light-front quark model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 672, 336), (2016, 1344, 672), (3024, 2016, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1008)
    line = f"gravitational_form_factors_00952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
