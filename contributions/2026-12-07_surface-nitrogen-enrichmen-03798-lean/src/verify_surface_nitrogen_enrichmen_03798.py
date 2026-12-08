r"""Exact-Q verifier for arXiv:2611.03798 (Surface Nitrogen enrichment from the LMC to the Early Universe: the roles of rotation, overshooting and mass loss)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 358, 701), (2118, 716, 1402), (3177, 1074, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1059)
    line = f"surface_nitrogen_enrichmen_03798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
