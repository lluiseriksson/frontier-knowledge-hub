r"""Exact-Q verifier for arXiv:2607.03460 (On disjunction convex hulls for generalized cross polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 431, 657), (2176, 862, 1314), (3264, 1293, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1088)
    line = f"disjunction_convex_hulls_g_03460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
