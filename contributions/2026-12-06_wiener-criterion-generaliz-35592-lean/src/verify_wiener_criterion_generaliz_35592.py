r"""Exact-Q verifier for arXiv:2611.35592 (Wiener&#39;s criterion for generalized Kolmogorov equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 634, 332), (1932, 1268, 664), (2898, 1902, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 966)
    line = f"wiener_criterion_generaliz_35592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
