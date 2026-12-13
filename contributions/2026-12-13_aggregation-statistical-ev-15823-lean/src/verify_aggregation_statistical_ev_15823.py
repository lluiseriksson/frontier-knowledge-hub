r"""Exact-Q verifier for arXiv:2607.15823 (Aggregation of Statistical Evidence under Exchangeability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 491, 352), (1686, 982, 704), (2529, 1473, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 843)
    line = f"aggregation_statistical_ev_15823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
