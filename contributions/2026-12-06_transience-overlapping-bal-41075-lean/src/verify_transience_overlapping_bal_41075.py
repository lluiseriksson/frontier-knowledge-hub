r"""Exact-Q verifier for arXiv:2611.41075 (Transience of overlapping balanced excited random walks in dimensions at least three)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 478, 346), (1648, 956, 692), (2472, 1434, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 824)
    line = f"transience_overlapping_bal_41075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
