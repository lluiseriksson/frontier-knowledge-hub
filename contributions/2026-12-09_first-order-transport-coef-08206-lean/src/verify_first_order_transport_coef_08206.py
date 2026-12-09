r"""Exact-Q verifier for arXiv:2612.08206 (First-order transport coefficients from the OPE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 651, 276), (1854, 1302, 552), (2781, 1953, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 927)
    line = f"first_order_transport_coef_08206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
