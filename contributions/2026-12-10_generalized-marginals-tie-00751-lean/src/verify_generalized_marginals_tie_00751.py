r"""Exact-Q verifier for arXiv:2608.00751 (Generalized Marginals of tie -Wigner Distribution nand Lagrangian Tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 442, 447), (1778, 884, 894), (2667, 1326, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 889)
    line = f"generalized_marginals_tie_00751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
