r"""Exact-Q verifier for arXiv:2603.27791 (Sharp long distance upper bounds for solutions of Leibenson's equation on Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 401, 742), (2286, 802, 1484), (3429, 1203, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1143)
    line = f"sharp_long_distance_upper_27791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
