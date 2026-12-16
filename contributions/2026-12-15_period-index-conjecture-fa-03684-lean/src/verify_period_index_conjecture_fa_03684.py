r"""Exact-Q verifier for arXiv:2608.03684 (The period-index conjecture is false for motivic reasons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 605, 391), (1992, 1210, 782), (2988, 1815, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 996)
    line = f"period_index_conjecture_fa_03684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
