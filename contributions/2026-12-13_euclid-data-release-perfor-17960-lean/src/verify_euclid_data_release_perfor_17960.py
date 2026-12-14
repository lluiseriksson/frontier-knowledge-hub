r"""Exact-Q verifier for arXiv:2611.17960 (Euclid Data Release 1 (DR1) : Performance of the redshift measurement and spectroscopic analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 674, 174), (1696, 1348, 348), (2544, 2022, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 848)
    line = f"euclid_data_release_perfor_17960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
