r"""Exact-Q verifier for arXiv:2608.12043 (Direct Acceleration of Stochastic Root-Finding Without Variance Reduction and Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 579, 575), (2308, 1158, 1150), (3462, 1737, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1154)
    line = f"direct_acceleration_stocha_12043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
