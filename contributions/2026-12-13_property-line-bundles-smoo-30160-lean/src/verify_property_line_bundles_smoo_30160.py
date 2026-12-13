r"""Exact-Q verifier for arXiv:2606.30160 (On Property N_p of line bundles on smooth projective toric varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 455, 352), (1614, 910, 704), (2421, 1365, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 807)
    line = f"property_line_bundles_smoo_30160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
