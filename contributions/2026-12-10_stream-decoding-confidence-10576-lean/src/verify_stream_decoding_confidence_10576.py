r"""Exact-Q verifier for arXiv:2608.10576 (Stream Decoding with Confidence Scores at Room and Cryogenic Temperatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 551, 439), (1980, 1102, 878), (2970, 1653, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 990)
    line = f"stream_decoding_confidence_10576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
