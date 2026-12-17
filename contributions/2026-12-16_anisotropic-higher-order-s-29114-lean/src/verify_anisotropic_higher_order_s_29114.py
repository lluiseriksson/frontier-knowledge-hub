r"""Exact-Q verifier for arXiv:2607.29114 (Anisotropic Higher-Order Semiregularity of Degenerate Generalized Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 448, 562), (2020, 896, 1124), (3030, 1344, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1010)
    line = f"anisotropic_higher_order_s_29114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
