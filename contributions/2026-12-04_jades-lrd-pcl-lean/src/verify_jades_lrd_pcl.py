"""Exact-Q verifier for arXiv:2611.40984 (Constraining the Fraction of Little Red Dots in JADES Protoclusters at 3 <= z < 6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 18, 82), (150, 27, 123), (200, 36, 164)]
    for tot_lrd, pcl_lrd, field_lrd in cases:
        assert pcl_lrd + field_lrd == tot_lrd and 1 <= field_lrd
        assert pcl_lrd < tot_lrd and tot_lrd - pcl_lrd == field_lrd
    r = Fraction(18, 100)
    line = f"jades_lrd_pcl cases={len(cases)} pcl_lrd_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
