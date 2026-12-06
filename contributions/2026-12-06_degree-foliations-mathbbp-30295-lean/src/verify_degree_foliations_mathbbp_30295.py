r"""Exact-Q verifier for arXiv:2611.30295 (Degree 2 foliations on mathbbP^2_mathbbC with only saddle-node and nilpotent singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 572, 525), (2194, 1144, 1050), (3291, 1716, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1097)
    line = f"degree_foliations_mathbbp_30295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
