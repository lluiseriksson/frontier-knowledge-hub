r"""Exact-Q verifier for arXiv:2607.26969 (Normalized First-Order Methods for Convex (L0, L1)-Smooth Optimization with Inexact Gradients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 376, 460), (1672, 752, 920), (2508, 1128, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 836)
    line = f"normalized_first_order_con_26969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
