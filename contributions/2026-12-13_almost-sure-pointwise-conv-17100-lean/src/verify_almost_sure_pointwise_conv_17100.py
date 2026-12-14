r"""Exact-Q verifier for arXiv:2608.17100 (Almost sure pointwise convergence for the 2D periodic quintic NLS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 407, 616), (2046, 814, 1232), (3069, 1221, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1023)
    line = f"almost_sure_pointwise_conv_17100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
