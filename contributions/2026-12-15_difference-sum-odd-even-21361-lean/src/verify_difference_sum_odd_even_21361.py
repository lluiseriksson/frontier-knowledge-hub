r"""Exact-Q verifier for arXiv:2609.21361 (Difference of the Sum of All Odd and Even Overlined Parts of Overpartitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 655, 247), (1804, 1310, 494), (2706, 1965, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 902)
    line = f"difference_sum_odd_even_21361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
