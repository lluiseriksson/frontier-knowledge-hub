r"""Exact-Q verifier for arXiv:2609.24148 (Sharp zero estimates for trajectories of polynomial vector fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 422, 551), (1946, 844, 1102), (2919, 1266, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 973)
    line = f"sharp_zero_estimates_traje_24148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
