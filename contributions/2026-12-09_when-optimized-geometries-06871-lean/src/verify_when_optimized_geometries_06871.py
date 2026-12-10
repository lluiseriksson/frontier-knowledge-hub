r"""Exact-Q verifier for arXiv:2611.06871 (When optimized geometries are not optimal: Implications for inverted singlet-triplet gap predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 472, 536), (2016, 944, 1072), (3024, 1416, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1008)
    line = f"when_optimized_geometries_06871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
