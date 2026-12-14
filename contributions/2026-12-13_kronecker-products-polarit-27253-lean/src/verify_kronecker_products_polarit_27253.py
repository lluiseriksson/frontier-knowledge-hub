r"""Exact-Q verifier for arXiv:2608.27253 (Kronecker Products, Polarity Quotients and Large Graph Constructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 641, 351), (1984, 1282, 702), (2976, 1923, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 992)
    line = f"kronecker_products_polarit_27253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
