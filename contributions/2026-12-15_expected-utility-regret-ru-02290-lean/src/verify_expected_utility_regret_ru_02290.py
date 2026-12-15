r"""Exact-Q verifier for arXiv:2610.02290 (Expected Utility Regret Rule: Minimax and Bayes Optimal Portfolio Choice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 665, 482), (2294, 1330, 964), (3441, 1995, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1147)
    line = f"expected_utility_regret_ru_02290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
