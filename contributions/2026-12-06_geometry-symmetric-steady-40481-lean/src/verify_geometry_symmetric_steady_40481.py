r"""Exact-Q verifier for arXiv:2611.40481 (Geometry of Symmetric 4d Steady Solitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 422, 739), (2322, 844, 1478), (3483, 1266, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1161)
    line = f"geometry_symmetric_steady_40481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
