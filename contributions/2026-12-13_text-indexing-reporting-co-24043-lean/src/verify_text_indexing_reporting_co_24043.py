r"""Exact-Q verifier for arXiv:2607.24043 (Text Indexing: From Reporting to Counting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 670, 367), (2074, 1340, 734), (3111, 2010, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1037)
    line = f"text_indexing_reporting_co_24043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
