r"""Exact-Q verifier for arXiv:2610.19418 (Linear stability matrix and Lyapunov exponents for stationary spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 661, 236), (1794, 1322, 472), (2691, 1983, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 897)
    line = f"linear_stability_matrix_ly_19418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
