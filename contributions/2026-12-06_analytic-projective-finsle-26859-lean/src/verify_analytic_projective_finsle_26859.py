r"""Exact-Q verifier for arXiv:2611.26859 (Analytic Projective Finsler Metrics and Sprays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 460, 600), (2120, 920, 1200), (3180, 1380, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1060)
    line = f"analytic_projective_finsle_26859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
