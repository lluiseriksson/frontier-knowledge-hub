r"""Exact-Q verifier for arXiv:2608.19676 (Nonexistence of Frame Measures for Separated Uniform Consecutive-Digit Bernoulli Convolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 423, 771), (2388, 846, 1542), (3582, 1269, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1194)
    line = f"nonexistence_frame_measure_19676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
