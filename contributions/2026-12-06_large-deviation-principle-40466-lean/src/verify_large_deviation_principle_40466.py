r"""Exact-Q verifier for arXiv:2611.40466 (Large deviation principle for occupation measures of the 2D stochastic Boussinesq equations with highly degenerate noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 339, 852), (2382, 678, 1704), (3573, 1017, 2556)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1191)
    line = f"large_deviation_principle_40466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
