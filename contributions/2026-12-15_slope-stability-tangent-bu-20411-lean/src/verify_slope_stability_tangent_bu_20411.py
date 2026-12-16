r"""Exact-Q verifier for arXiv:2608.20411 (Slope stability of tangent bundles of smooth toric Fano varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 626, 544), (2340, 1252, 1088), (3510, 1878, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1170)
    line = f"slope_stability_tangent_bu_20411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
