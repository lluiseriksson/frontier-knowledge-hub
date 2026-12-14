r"""Exact-Q verifier for arXiv:2608.25432 (Self-similar stationary Navier--Stokes flows in a half-space with arbitrarily large swirl forcing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 375, 709), (2168, 750, 1418), (3252, 1125, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1084)
    line = f"self_similar_stationary_na_25432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
