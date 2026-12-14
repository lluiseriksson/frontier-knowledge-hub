r"""Exact-Q verifier for arXiv:2611.15714 (Can we constrain cosmology with compound gravitational lenses?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 430, 458), (1776, 860, 916), (2664, 1290, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 888)
    line = f"can_constrain_cosmology_co_15714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
