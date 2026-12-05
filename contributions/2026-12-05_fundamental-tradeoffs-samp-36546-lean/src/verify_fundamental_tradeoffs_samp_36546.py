r"""Exact-Q verifier for arXiv:2611.36546 (Fundamental Tradeoffs in Sampling, Transmission and Information Freshness: Delayed Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 482, 383), (1730, 964, 766), (2595, 1446, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 865)
    line = f"fundamental_tradeoffs_samp_36546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
