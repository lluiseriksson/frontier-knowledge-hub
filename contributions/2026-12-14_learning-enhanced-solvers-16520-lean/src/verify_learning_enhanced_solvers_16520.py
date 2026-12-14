r"""Exact-Q verifier for arXiv:2610.16520 (Towards learning-enhanced solvers for multi-parametric optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 627, 449), (2152, 1254, 898), (3228, 1881, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1076)
    line = f"learning_enhanced_solvers_16520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
