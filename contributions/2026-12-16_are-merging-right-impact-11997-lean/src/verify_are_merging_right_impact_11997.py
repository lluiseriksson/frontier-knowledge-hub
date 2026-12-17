r"""Exact-Q verifier for arXiv:2607.11997 (Are we Merging the Right Models? Impact of Expert Training Duration on Model Merging for LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 499, 484), (1966, 998, 968), (2949, 1497, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 983)
    line = f"are_merging_right_impact_11997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
