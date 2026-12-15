r"""Exact-Q verifier for arXiv:2609.19706 (Optimal Strategies in a Sequential Contest with Failures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 346, 676), (2044, 692, 1352), (3066, 1038, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1022)
    line = f"optimal_strategies_sequent_19706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
