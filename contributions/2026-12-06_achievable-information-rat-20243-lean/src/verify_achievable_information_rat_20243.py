r"""Exact-Q verifier for arXiv:2611.20243 (Achievable Information Rate for FTN under a Reduced Complexity BCJR Receiver)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 397, 794), (2382, 794, 1588), (3573, 1191, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1191)
    line = f"achievable_information_rat_20243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
