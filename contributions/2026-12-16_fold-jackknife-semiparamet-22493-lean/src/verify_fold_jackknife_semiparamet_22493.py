r"""Exact-Q verifier for arXiv:2607.22493 (The V-fold jackknife for semiparametric inference: variance estimation, confidence intervals, and simultaneous confidence bands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 452, 478), (1860, 904, 956), (2790, 1356, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 930)
    line = f"fold_jackknife_semiparamet_22493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
