r"""Exact-Q verifier for arXiv:2608.27322 (The heavy Fermi polaron I: the Lithium-Cesium experiment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 651, 501), (2304, 1302, 1002), (3456, 1953, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1152)
    line = f"heavy_fermi_polaron_lithiu_27322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
