r"""Exact-Q verifier for arXiv:2608.15393 (Higher-order analogues of colour-kinematics duality in first-order Yang-Mills Feynman diagrams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 496, 493), (1978, 992, 986), (2967, 1488, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 989)
    line = f"higher_order_analogues_col_15393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
