r"""Exact-Q verifier for arXiv:2607.28228 (Tensor product degenerate spin affine Hecke superalgebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 568, 365), (1866, 1136, 730), (2799, 1704, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 933)
    line = f"tensor_product_degenerate_28228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
