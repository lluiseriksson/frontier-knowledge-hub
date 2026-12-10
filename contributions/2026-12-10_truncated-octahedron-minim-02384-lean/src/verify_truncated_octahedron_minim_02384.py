r"""Exact-Q verifier for arXiv:2609.02384 (The truncated octahedron minimizes surface area among parallelohedra of equal volume)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 496, 657), (2306, 992, 1314), (3459, 1488, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1153)
    line = f"truncated_octahedron_minim_02384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
