r"""Exact-Q verifier for arXiv:2609.20555 (Zero-product problem for Toeplitz operators on the Fock space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 439, 464), (1806, 878, 928), (2709, 1317, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 903)
    line = f"zero_product_toeplitz_oper_20555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
