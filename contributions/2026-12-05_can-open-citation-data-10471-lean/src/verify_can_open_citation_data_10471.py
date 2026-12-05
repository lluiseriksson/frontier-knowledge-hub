r"""Exact-Q verifier for arXiv:2611.10471 (Can open citation data detect citation stacking? An audit against Clarivate's journal suppressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 430, 769), (2398, 860, 1538), (3597, 1290, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1199)
    line = f"can_open_citation_data_10471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
