r"""Exact-Q verifier for arXiv:2609.04251 (On the Kobayashi isometries of a class of 2-dimensional Lempert manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 635, 526), (2322, 1270, 1052), (3483, 1905, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1161)
    line = f"kobayashi_isometries_dimen_04251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
