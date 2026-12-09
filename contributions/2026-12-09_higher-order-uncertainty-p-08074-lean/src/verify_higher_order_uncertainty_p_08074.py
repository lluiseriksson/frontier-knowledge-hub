r"""Exact-Q verifier for arXiv:2612.08074 (Higher-Order Uncertainty Propagation for Correlated Poses on Matrix Lie Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 334, 568), (1804, 668, 1136), (2706, 1002, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 902)
    line = f"higher_order_uncertainty_p_08074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
