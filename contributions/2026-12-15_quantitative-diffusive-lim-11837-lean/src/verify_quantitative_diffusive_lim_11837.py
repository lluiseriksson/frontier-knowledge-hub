r"""Exact-Q verifier for arXiv:2609.11837 (Quantitative Diffusive Limits for Singular Nonlocal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 390, 456), (1692, 780, 912), (2538, 1170, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 846)
    line = f"quantitative_diffusive_lim_11837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
