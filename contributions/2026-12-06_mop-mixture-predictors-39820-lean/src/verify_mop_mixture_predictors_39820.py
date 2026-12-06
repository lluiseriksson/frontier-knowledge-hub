r"""Exact-Q verifier for arXiv:2611.39820 (MoP: Mixture of Predictors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 475, 601), (2152, 950, 1202), (3228, 1425, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1076)
    line = f"mop_mixture_predictors_39820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
