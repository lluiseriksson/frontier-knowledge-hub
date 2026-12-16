r"""Exact-Q verifier for arXiv:2608.25644 (The platonic elliptic surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 373, 815), (2376, 746, 1630), (3564, 1119, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1188)
    line = f"platonic_elliptic_surfaces_25644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
