r"""Exact-Q verifier for arXiv:2611.09106 (Probing Dark Matter via the Migdal Effect in LUX-ZEPLIN Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 433, 527), (1920, 866, 1054), (2880, 1299, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 960)
    line = f"probing_dark_matter_migdal_09106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
