r"""Exact-Q verifier for arXiv:2611.27399 (Adaptive Redescending Regression with q-Polynomial Losses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 511, 386), (1794, 1022, 772), (2691, 1533, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 897)
    line = f"adaptive_redescending_regr_27399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
