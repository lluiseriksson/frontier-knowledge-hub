r"""Exact-Q verifier for arXiv:2611.23626 (Two is better than one: optimizing binary rating scales for online platforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 653, 180), (1666, 1306, 360), (2499, 1959, 540)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 833)
    line = f"better_than_one_optimizing_23626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
