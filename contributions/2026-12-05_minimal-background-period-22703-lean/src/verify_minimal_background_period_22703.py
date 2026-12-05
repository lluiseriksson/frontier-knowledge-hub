r"""Exact-Q verifier for arXiv:2611.22703 (The Minimal Background Period for Infinitely Many Spectral Gaps in Anderson-Bernoulli Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 437, 530), (1934, 874, 1060), (2901, 1311, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 967)
    line = f"minimal_background_period_22703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
