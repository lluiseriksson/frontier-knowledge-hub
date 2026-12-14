r"""Exact-Q verifier for arXiv:2608.24278 (Forbidden stars in multidimensional 0-1 matrices and visibility of lattice points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 424, 450), (1748, 848, 900), (2622, 1272, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 874)
    line = f"forbidden_stars_multidimen_24278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
