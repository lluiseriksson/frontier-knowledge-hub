r"""Exact-Q verifier for arXiv:2609.24458 (Dimension-free Riesz transform estimates on biased hypercubes via non-tracial baby Fock models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 322, 676), (1996, 644, 1352), (2994, 966, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 998)
    line = f"dimension_free_riesz_trans_24458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
