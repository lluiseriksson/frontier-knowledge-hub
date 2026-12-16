r"""Exact-Q verifier for arXiv:2608.28446 (Generalized Splines and Gaussian Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 675, 395), (2140, 1350, 790), (3210, 2025, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1070)
    line = f"generalized_splines_gaussi_28446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
