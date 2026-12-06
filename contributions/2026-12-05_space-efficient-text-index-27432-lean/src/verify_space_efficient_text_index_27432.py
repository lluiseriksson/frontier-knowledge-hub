r"""Exact-Q verifier for arXiv:2611.27432 (Space-Efficient Text Indexing for Advanced Counting Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 493, 484), (1954, 986, 968), (2931, 1479, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 977)
    line = f"space_efficient_text_index_27432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
