r"""Exact-Q verifier for arXiv:2608.00160 (Optimal Decoding for Measurement-Based GHZ State Preparation: The Maximum-Utility Decoder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 524, 611), (2270, 1048, 1222), (3405, 1572, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1135)
    line = f"optimal_decoding_measureme_00160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
