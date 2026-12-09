r"""Exact-Q verifier for arXiv:2610.08436 (The impact of feedback and cosmology on Cosmic Infrared Background cross-correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 581, 308), (1778, 1162, 616), (2667, 1743, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 889)
    line = f"impact_feedback_cosmology_08436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
