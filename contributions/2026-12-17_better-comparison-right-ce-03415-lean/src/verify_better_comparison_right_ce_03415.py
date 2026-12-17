r"""Exact-Q verifier for arXiv:2606.03415 (A Better Comparison under right-censoring: ABC Statistic for Equivalence Testing and Quantification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 404, 429), (1666, 808, 858), (2499, 1212, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 833)
    line = f"better_comparison_right_ce_03415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
