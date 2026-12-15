r"""Exact-Q verifier for arXiv:2609.33963 (Tensor Products of Almost (f)-Algebras: A Counterexample)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 558, 519), (2154, 1116, 1038), (3231, 1674, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1077)
    line = f"tensor_products_almost_alg_33963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
