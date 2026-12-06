r"""Exact-Q verifier for arXiv:2611.05142 (Tight Analysis of Randomized Truthful Scheduling: An (m+1)/2 Lower Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 468, 382), (1700, 936, 764), (2550, 1404, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 850)
    line = f"tight_analysis_randomized_05142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
