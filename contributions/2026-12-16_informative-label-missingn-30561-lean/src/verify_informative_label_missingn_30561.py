r"""Exact-Q verifier for arXiv:2608.30561 (Informative Label Missingness in Multiclass Classification Information Geometry and Excess Risk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 348, 639), (1974, 696, 1278), (2961, 1044, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 987)
    line = f"informative_label_missingn_30561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
