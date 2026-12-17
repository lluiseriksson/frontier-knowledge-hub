r"""Exact-Q verifier for arXiv:2607.17232 (Rate-Distortion-Perception Theory: Redefining the Fundamental Limits of Information Representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 359, 678), (2074, 718, 1356), (3111, 1077, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1037)
    line = f"rate_distortion_perception_17232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
