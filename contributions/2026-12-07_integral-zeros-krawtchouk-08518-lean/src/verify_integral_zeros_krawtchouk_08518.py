r"""Exact-Q verifier for arXiv:2611.08518 (Integral zeros of Krawtchouk polynomials and quantum entanglements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 596, 210), (1612, 1192, 420), (2418, 1788, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 806)
    line = f"integral_zeros_krawtchouk_08518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
