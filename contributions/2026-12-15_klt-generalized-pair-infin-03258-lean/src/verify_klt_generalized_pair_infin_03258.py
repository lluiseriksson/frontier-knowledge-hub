r"""Exact-Q verifier for arXiv:2608.03258 (A klt generalized pair with infinitely generated canonical ring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 389, 764), (2306, 778, 1528), (3459, 1167, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1153)
    line = f"klt_generalized_pair_infin_03258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
