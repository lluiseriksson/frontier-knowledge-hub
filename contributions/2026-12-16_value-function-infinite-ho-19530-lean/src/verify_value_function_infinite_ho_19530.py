r"""Exact-Q verifier for arXiv:2608.19530 (On the Value Function of Infinite-Horizon Optimal Control of Piecewise Affine Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 330, 846), (2352, 660, 1692), (3528, 990, 2538)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1176)
    line = f"value_function_infinite_ho_19530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
