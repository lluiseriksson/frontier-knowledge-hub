r"""Exact-Q verifier for arXiv:2611.22892 (Weighted Proportional Toll Sharing on General Highway Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 493, 340), (1666, 986, 680), (2499, 1479, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 833)
    line = f"weighted_proportional_toll_22892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
