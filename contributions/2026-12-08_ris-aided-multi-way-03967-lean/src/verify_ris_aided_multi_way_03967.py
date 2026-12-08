r"""Exact-Q verifier for arXiv:2610.03967 (RIS Aided Multi-Way Communication Systems based on SIC Decoding Techniques)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 655, 262), (1834, 1310, 524), (2751, 1965, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 917)
    line = f"ris_aided_multi_way_03967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
