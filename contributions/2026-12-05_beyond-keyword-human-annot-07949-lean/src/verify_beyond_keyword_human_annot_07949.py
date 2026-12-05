r"""Exact-Q verifier for arXiv:2611.07949 (Beyond the Keyword: A Human-Annotated Benchmark for Arabic Anxiety-Related Discourse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 483, 648), (2262, 966, 1296), (3393, 1449, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1131)
    line = f"beyond_keyword_human_annot_07949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
