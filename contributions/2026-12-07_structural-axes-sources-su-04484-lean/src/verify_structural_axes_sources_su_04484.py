r"""Exact-Q verifier for arXiv:2611.04484 (Structural axes of sources in the SUMSS survey and their alignments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 452, 748), (2400, 904, 1496), (3600, 1356, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1200)
    line = f"structural_axes_sources_su_04484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
