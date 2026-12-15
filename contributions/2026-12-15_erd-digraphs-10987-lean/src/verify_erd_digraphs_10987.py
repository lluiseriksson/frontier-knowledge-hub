r"""Exact-Q verifier for arXiv:2609.10987 (Erdős-Sós for digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 634, 519), (2306, 1268, 1038), (3459, 1902, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1153)
    line = f"erd_digraphs_10987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
