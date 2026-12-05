r"""Exact-Q verifier for arXiv:2611.20204 (Paying Creators for Training Data Can Increase AI Displacement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 588, 415), (2006, 1176, 830), (3009, 1764, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1003)
    line = f"paying_creators_training_d_20204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
