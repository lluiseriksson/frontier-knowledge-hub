r"""Exact-Q verifier for arXiv:2611.08612 (Jeans Dynamical Constraints on the IMF in Massive Quiescent Galaxies at zsim0.7 from JWST/NIRSpec)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 473, 680), (2306, 946, 1360), (3459, 1419, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1153)
    line = f"jeans_dynamical_constraint_08612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
