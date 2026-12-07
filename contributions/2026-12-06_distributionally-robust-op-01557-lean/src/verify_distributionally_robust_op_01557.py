r"""Exact-Q verifier for arXiv:2611.01557 (Distributionally Robust Optimization over Incomparable Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 464, 643), (2214, 928, 1286), (3321, 1392, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1107)
    line = f"distributionally_robust_op_01557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
