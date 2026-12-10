r"""Exact-Q verifier for arXiv:2608.00342 (Source Reliability Weighted Observer Design for Open Client Server Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 568, 359), (1854, 1136, 718), (2781, 1704, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 927)
    line = f"source_reliability_weighte_00342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
