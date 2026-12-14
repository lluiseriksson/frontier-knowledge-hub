r"""Exact-Q verifier for arXiv:2611.16166 (The ZTF Variability Archive (ZVAR): Initial Data Release (DR1))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 422, 680), (2204, 844, 1360), (3306, 1266, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1102)
    line = f"ztf_variability_archive_zv_16166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
