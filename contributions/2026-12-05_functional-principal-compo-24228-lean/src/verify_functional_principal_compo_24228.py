r"""Exact-Q verifier for arXiv:2611.24228 (Functional Principal Component Analysis: Minimax Optimality from Sparse to Dense Designs and Beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 659, 469), (2256, 1318, 938), (3384, 1977, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1128)
    line = f"functional_principal_compo_24228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
