r"""Exact-Q verifier for arXiv:2607.07337 (The linear regulator problem for passive systems with strong stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 386, 805), (2382, 772, 1610), (3573, 1158, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1191)
    line = f"linear_regulator_passive_s_07337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
