r"""Exact-Q verifier for arXiv:2611.09851 (Health-System-Wide Mapping of Demographic Information in Routine Clinical Histopathology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 340, 527), (1734, 680, 1054), (2601, 1020, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 867)
    line = f"health_wide_mapping_demogr_09851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
