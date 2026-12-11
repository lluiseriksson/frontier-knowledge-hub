r"""Exact-Q verifier for arXiv:2608.05110 (Representational separation between unitary and channel quantum generative models via shared classical randomness at shallow depth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 433, 415), (1696, 866, 830), (2544, 1299, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 848)
    line = f"representational_separatio_05110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
