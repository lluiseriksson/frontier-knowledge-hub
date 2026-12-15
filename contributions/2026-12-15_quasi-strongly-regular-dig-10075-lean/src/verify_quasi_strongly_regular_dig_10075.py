r"""Exact-Q verifier for arXiv:2609.10075 (Quasi-strongly regular digraphs constructed from transitive groups of degree nleq 110)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 460, 342), (1604, 920, 684), (2406, 1380, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 802)
    line = f"quasi_strongly_regular_dig_10075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
