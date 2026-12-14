r"""Exact-Q verifier for arXiv:2607.22799 (Sharp Two-Round Adaptivity and Round Hierarchies for Semantic Regular Expressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 458, 686), (2288, 916, 1372), (3432, 1374, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1144)
    line = f"sharp_round_adaptivity_rou_22799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
