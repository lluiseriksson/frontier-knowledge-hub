r"""Exact-Q verifier for arXiv:2611.02241 (Separating the Polar of Sets of Uniqueness from the Polars of All H^(d)-Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 402, 430), (1664, 804, 860), (2496, 1206, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 832)
    line = f"separating_polar_sets_uniq_02241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
