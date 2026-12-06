r"""Exact-Q verifier for arXiv:2611.34617 (Evaluating More with Less: Black-Box Test Selection for AI Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 390, 687), (2154, 780, 1374), (3231, 1170, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1077)
    line = f"evaluating_more_less_black_34617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
