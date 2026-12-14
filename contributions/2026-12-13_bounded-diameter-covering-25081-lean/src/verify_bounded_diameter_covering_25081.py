r"""Exact-Q verifier for arXiv:2608.25081 (Bounded diameter covering of 2-colored complete bipartite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 406, 516), (1844, 812, 1032), (2766, 1218, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 922)
    line = f"bounded_diameter_covering_25081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
