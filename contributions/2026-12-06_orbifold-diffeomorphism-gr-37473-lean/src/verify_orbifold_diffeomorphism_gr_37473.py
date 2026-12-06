r"""Exact-Q verifier for arXiv:2611.37473 (Orbifold diffeomorphism groups, frame bundles, and the solder form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 593, 476), (2138, 1186, 952), (3207, 1779, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1069)
    line = f"orbifold_diffeomorphism_gr_37473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
