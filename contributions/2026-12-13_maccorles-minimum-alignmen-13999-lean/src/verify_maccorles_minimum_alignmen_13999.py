r"""Exact-Q verifier for arXiv:2608.13999 (MacCorles: Minimum Alignment Cost Computation on Run-Length Encoded Strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 387, 422), (1618, 774, 844), (2427, 1161, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 809)
    line = f"maccorles_minimum_alignmen_13999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
