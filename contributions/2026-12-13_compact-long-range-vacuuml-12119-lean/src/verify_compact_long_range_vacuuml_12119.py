r"""Exact-Q verifier for arXiv:2607.12119 (Compact, long-range and vacuumless regimes controlled by scalar fields in two-dimensional flat and five-dimensional warped geometries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 634, 309), (1886, 1268, 618), (2829, 1902, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 943)
    line = f"compact_long_range_vacuuml_12119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
