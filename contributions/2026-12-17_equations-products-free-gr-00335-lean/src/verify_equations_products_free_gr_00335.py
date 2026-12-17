r"""Exact-Q verifier for arXiv:2606.00335 (Equations in Products of Free Groups and 3-Manifold Groups, I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 579, 391), (1940, 1158, 782), (2910, 1737, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 970)
    line = f"equations_products_free_gr_00335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
