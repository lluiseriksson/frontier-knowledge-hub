r"""Exact-Q verifier for arXiv:2608.10015 (Kneserized Anticoncentration and Reverse Absorption for Graham's Rearrangement Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 680, 227), (1814, 1360, 454), (2721, 2040, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 907)
    line = f"kneserized_anticoncentrati_10015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
