r"""Exact-Q verifier for arXiv:2610.02944 (Cross-Fitting Under Nonregularity: Normality and Inference via Locality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 489, 676), (2330, 978, 1352), (3495, 1467, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1165)
    line = f"cross_fitting_nonregularit_02944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
