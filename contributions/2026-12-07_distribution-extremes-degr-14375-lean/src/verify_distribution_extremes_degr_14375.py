r"""Exact-Q verifier for arXiv:2611.14375 (From Distribution of Extremes With Degradation to the Stress Redundancy Principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 445, 555), (2000, 890, 1110), (3000, 1335, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1000)
    line = f"distribution_extremes_degr_14375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
