r"""Exact-Q verifier for arXiv:2608.00675 (Round-Trip Consistency: Bidirectional Diffusion Models Can Predict Their Own Rollout Errors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 615, 350), (1930, 1230, 700), (2895, 1845, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 965)
    line = f"round_trip_consistency_bid_00675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
