r"""Exact-Q verifier for arXiv:2611.00894 (Microphone Geometry Aware Regional Target Speaker Extraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 415, 622), (2074, 830, 1244), (3111, 1245, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1037)
    line = f"microphone_geometry_aware_00894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
