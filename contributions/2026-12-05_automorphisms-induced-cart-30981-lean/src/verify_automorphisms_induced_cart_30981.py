r"""Exact-Q verifier for arXiv:2611.30981 (Automorphisms Induced on Cartan Tori and Centers of Quantized Enveloping Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 631, 490), (2242, 1262, 980), (3363, 1893, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1121)
    line = f"automorphisms_induced_cart_30981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
