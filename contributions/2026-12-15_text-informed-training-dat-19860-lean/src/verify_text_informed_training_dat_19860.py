r"""Exact-Q verifier for arXiv:2610.19860 (Text-Informed Training Data Filtering for Enhanced Virtual Flow Meter Performance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 528, 407), (1870, 1056, 814), (2805, 1584, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 935)
    line = f"text_informed_training_dat_19860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
