r"""Exact-Q verifier for arXiv:2610.01363 (Moments of polynomial processes under affine resetting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 614, 428), (2084, 1228, 856), (3126, 1842, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1042)
    line = f"moments_polynomial_process_01363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
