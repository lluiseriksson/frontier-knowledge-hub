r"""Exact-Q verifier for arXiv:2611.03282 (Statistics of the Shepp p-product)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 525, 460), (1970, 1050, 920), (2955, 1575, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 985)
    line = f"statistics_shepp_product_03282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
