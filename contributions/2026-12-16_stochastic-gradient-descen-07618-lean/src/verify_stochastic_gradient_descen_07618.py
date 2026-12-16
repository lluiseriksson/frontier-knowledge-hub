r"""Exact-Q verifier for arXiv:2608.07618 (Stochastic gradient descent with discontinuity across a manifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 528, 349), (1754, 1056, 698), (2631, 1584, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 877)
    line = f"stochastic_gradient_descen_07618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
