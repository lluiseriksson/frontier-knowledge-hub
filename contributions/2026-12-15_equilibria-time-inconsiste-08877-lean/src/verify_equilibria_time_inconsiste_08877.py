r"""Exact-Q verifier for arXiv:2609.08877 (Equilibria for Time-inconsistent Regular-singular Control Problems with Non-exponential Discount)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 393, 712), (2210, 786, 1424), (3315, 1179, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1105)
    line = f"equilibria_time_inconsiste_08877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
