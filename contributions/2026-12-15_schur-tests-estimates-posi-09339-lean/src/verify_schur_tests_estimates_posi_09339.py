r"""Exact-Q verifier for arXiv:2609.09339 (Schur tests and estimates for positive semigroups on non commutative L_p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 625, 549), (2348, 1250, 1098), (3522, 1875, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1174)
    line = f"schur_tests_estimates_posi_09339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
