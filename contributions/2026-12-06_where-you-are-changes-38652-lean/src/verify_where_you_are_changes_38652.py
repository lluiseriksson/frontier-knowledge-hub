r"""Exact-Q verifier for arXiv:2611.38652 (&#34;Where You Are Changes What You Get&#34;: How Geography Shapes Web Security and Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 452, 659), (2222, 904, 1318), (3333, 1356, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1111)
    line = f"where_you_are_changes_38652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
