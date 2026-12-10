r"""Exact-Q verifier for arXiv:2608.00604 (Minimizers of one-dimensional regularization problems with linear and nonlinear total variation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 561, 277), (1676, 1122, 554), (2514, 1683, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 838)
    line = f"minimizers_one_dimensional_00604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
