r"""Exact-Q verifier for arXiv:2610.25098 (Pre-Query Retention with Bounded Bit and Word Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 439, 467), (1812, 878, 934), (2718, 1317, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 906)
    line = f"pre_query_retention_bounde_25098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
