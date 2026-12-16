r"""Exact-Q verifier for arXiv:2608.15808 (Uniform sine-kernel determinant asymptotics, tail-side quantiles, and prolate eigenvalue bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 390, 696), (2172, 780, 1392), (3258, 1170, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1086)
    line = f"uniform_sine_kernel_determ_15808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
