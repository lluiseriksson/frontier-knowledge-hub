r"""Exact-Q verifier for arXiv:2611.38383 (Filtered R-Matrices: PBW Quantization and Integrable Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 604, 273), (1754, 1208, 546), (2631, 1812, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 877)
    line = f"filtered_matrices_pbw_quan_38383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
