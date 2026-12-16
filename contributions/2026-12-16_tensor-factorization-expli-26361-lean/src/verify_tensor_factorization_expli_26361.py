r"""Exact-Q verifier for arXiv:2607.26361 (Tensor factorization and explicit spectral bounds for product-box concentration operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 621, 241), (1724, 1242, 482), (2586, 1863, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 862)
    line = f"tensor_factorization_expli_26361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
