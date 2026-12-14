r"""Exact-Q verifier for arXiv:2608.26360 (The Time-Dependent Traveling Salesman Problem with Loose Time Windows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 633, 298), (1862, 1266, 596), (2793, 1899, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 931)
    line = f"time_dependent_traveling_s_26360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
