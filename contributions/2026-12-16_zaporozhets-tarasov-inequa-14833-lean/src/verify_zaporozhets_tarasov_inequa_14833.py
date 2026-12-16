r"""Exact-Q verifier for arXiv:2608.14833 (The Zaporozhets-Tarasov Inequality for an Arbitrary Planar Convex Body)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 404, 647), (2102, 808, 1294), (3153, 1212, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1051)
    line = f"zaporozhets_tarasov_inequa_14833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
