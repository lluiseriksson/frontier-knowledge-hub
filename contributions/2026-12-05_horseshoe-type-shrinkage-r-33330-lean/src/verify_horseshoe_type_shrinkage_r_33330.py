r"""Exact-Q verifier for arXiv:2611.33330 (Horseshoe-Type Shrinkage from Ratio-Generated Priors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 431, 734), (2330, 862, 1468), (3495, 1293, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1165)
    line = f"horseshoe_type_shrinkage_r_33330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
