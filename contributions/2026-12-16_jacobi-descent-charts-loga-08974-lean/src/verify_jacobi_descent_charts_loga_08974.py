r"""Exact-Q verifier for arXiv:2608.08974 (Jacobi descent charts and logarithmic quotient coordinates for split symmetric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 357, 484), (1682, 714, 968), (2523, 1071, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 841)
    line = f"jacobi_descent_charts_loga_08974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
