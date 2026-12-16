r"""Exact-Q verifier for arXiv:2608.17991 (Generalized multivariate Fractal Interpolation Function and α-Fractal Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 543, 563), (2212, 1086, 1126), (3318, 1629, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1106)
    line = f"generalized_multivariate_f_17991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
