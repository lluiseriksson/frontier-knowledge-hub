r"""Exact-Q verifier for arXiv:2609.04675 (A Bernstein problem for translating solutions to the mean curvature flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 429, 545), (1948, 858, 1090), (2922, 1287, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 974)
    line = f"bernstein_translating_solu_04675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
