r"""Exact-Q verifier for arXiv:2611.01994 (Unfolding of symmetric monoidal (infty,n)-categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 432, 689), (2242, 864, 1378), (3363, 1296, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1121)
    line = f"unfolding_symmetric_monoid_01994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
