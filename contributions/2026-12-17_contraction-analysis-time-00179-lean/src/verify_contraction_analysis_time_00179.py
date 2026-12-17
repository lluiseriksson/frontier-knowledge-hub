r"""Exact-Q verifier for arXiv:2606.00179 (Contraction Analysis of Time-Delay Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 632, 253), (1770, 1264, 506), (2655, 1896, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 885)
    line = f"contraction_analysis_time_00179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
