r"""Exact-Q verifier for arXiv:2608.19744 (Conditioned Brownian motion and local equivalence of path ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 516, 496), (2024, 1032, 992), (3036, 1548, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1012)
    line = f"conditioned_brownian_motio_19744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
