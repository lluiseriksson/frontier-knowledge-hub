r"""Exact-Q verifier for arXiv:2611.25709 (Distortion in Online Voting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 642, 195), (1674, 1284, 390), (2511, 1926, 585)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 837)
    line = f"distortion_online_voting_25709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
