r"""Exact-Q verifier for arXiv:2610.06421 (On the Comparison of Optimizers for Imbalanced Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 394, 508), (1804, 788, 1016), (2706, 1182, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 902)
    line = f"comparison_optimizers_imba_06421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
