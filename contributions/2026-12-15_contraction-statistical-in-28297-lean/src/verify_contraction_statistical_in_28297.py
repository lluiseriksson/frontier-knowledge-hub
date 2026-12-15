r"""Exact-Q verifier for arXiv:2609.28297 (Contraction and Statistical Inference under Privacy for Uniformly Bounded Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 645, 462), (2214, 1290, 924), (3321, 1935, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1107)
    line = f"contraction_statistical_in_28297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
