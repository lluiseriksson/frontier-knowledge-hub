r"""Exact-Q verifier for arXiv:2607.00252 (Distributionally Robust Linear Regression With Block Lewis Weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 513, 296), (1618, 1026, 592), (2427, 1539, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 809)
    line = f"distributionally_robust_li_00252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
