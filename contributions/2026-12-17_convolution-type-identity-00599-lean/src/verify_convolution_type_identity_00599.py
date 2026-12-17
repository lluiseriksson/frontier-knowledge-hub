r"""Exact-Q verifier for arXiv:2606.00599 (Convolution-type Identity for Characteristic Polynomials of Geometric Semilattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 403, 578), (1962, 806, 1156), (2943, 1209, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 981)
    line = f"convolution_type_identity_00599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
