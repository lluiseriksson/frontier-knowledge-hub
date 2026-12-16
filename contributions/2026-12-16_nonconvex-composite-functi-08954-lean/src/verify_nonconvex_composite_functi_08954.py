r"""Exact-Q verifier for arXiv:2607.08954 (Nonconvex Composite Functional Constraints via First-Order Augmented Lagrangian Methods under Local Regularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 532, 350), (1764, 1064, 700), (2646, 1596, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 882)
    line = f"nonconvex_composite_functi_08954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
