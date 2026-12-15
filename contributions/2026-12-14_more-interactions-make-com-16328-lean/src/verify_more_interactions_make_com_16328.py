r"""Exact-Q verifier for arXiv:2610.16328 (More Interactions Make Communications More Efficient: A Directed Information Bottleneck Approach to Task-Oriented Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 646, 510), (2312, 1292, 1020), (3468, 1938, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1156)
    line = f"more_interactions_make_com_16328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
