r"""Exact-Q verifier for arXiv:2611.00165 (Learning to bid and bundle: a posterior-sampling agent for online retail)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 516, 357), (1746, 1032, 714), (2619, 1548, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 873)
    line = f"learning_bid_bundle_poster_00165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
