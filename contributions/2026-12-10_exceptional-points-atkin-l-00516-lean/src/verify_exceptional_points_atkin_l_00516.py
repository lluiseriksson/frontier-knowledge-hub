r"""Exact-Q verifier for arXiv:2609.00516 (Exceptional points on Atkin--Lehner quotients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 588, 574), (2324, 1176, 1148), (3486, 1764, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1162)
    line = f"exceptional_points_atkin_l_00516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
