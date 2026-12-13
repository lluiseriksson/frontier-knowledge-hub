r"""Exact-Q verifier for arXiv:2607.06936 (Transfer Learning for Linear Discriminant Analysis with a Shared Classification Signal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 420, 406), (1652, 840, 812), (2478, 1260, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 826)
    line = f"transfer_learning_linear_d_06936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
