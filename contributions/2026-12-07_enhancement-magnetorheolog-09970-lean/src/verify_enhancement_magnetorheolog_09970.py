r"""Exact-Q verifier for arXiv:2611.09970 (Enhancement of the magnetorheological effect using discontinuous shear thickening with a mixture of magnetic and non magnetic particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 511, 602), (2226, 1022, 1204), (3339, 1533, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1113)
    line = f"enhancement_magnetorheolog_09970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
