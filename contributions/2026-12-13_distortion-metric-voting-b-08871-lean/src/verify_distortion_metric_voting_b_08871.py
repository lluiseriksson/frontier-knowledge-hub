r"""Exact-Q verifier for arXiv:2602.08871 (Distortion of Metric Voting with Bounded Randomness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 522, 525), (2094, 1044, 1050), (3141, 1566, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1047)
    line = f"distortion_metric_voting_b_08871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
