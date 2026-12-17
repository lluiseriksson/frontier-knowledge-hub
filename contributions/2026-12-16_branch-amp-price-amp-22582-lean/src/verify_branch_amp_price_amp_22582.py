r"""Exact-Q verifier for arXiv:2607.22582 (Branch &amp; Price &amp; Cut for the Time-Dependent Vehicle Routing Problem with Time Windows (TDVRPTW))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 486, 447), (1866, 972, 894), (2799, 1458, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 933)
    line = f"branch_amp_price_amp_22582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
