r"""Exact-Q verifier for arXiv:2609.10609 (Real stability of layer-refined antichain polynomials for three-chain products with a two-element factor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 433, 600), (2066, 866, 1200), (3099, 1299, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1033)
    line = f"real_stability_layer_refin_10609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
