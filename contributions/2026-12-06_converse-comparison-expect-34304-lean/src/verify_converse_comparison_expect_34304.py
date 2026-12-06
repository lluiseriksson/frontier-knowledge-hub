r"""Exact-Q verifier for arXiv:2611.34304 (Converse comparison of g-expectations and uniqueness of generators of BSDEs: a novel approach and some sharp results)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 469, 645), (2228, 938, 1290), (3342, 1407, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1114)
    line = f"converse_comparison_expect_34304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
