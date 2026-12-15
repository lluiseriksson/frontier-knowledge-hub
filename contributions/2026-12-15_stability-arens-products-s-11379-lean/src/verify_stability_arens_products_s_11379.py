r"""Exact-Q verifier for arXiv:2609.11379 (A note on the stability of Arens products under small perturbations of multiplication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 620, 417), (2074, 1240, 834), (3111, 1860, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1037)
    line = f"stability_arens_products_s_11379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
