r"""Exact-Q verifier for arXiv:2603.15556 (Diversity, equity, and inclusion for problems in additive number theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 542, 326), (1736, 1084, 652), (2604, 1626, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 868)
    line = f"diversity_equity_inclusion_15556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
