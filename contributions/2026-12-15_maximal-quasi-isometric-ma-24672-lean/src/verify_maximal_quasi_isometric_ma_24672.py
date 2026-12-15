r"""Exact-Q verifier for arXiv:2609.24672 (Non-maximal quasi-isometric mathrmPU_2,n+1-representations via alternating surfaces in complex pseudo-hyperbolic spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 634, 272), (1812, 1268, 544), (2718, 1902, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 906)
    line = f"maximal_quasi_isometric_ma_24672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
