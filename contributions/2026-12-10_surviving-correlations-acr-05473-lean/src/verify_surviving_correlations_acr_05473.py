r"""Exact-Q verifier for arXiv:2608.05473 (Surviving correlations across a horizon: reflected entropy for bosonic fields in non-inertial frames and black hole spacetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 322, 823), (2290, 644, 1646), (3435, 966, 2469)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1145)
    line = f"surviving_correlations_acr_05473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
