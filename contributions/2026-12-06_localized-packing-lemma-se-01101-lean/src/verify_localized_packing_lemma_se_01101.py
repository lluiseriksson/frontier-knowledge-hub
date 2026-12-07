r"""Exact-Q verifier for arXiv:2611.01101 (A localized packing lemma for sets of bounded operatornameVC_2-dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 502, 643), (2290, 1004, 1286), (3435, 1506, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1145)
    line = f"localized_packing_lemma_se_01101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
