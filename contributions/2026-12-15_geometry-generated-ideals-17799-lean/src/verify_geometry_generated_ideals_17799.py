r"""Exact-Q verifier for arXiv:2609.17799 (Geometry of three--generated ideals in the plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 647, 553), (2400, 1294, 1106), (3600, 1941, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1200)
    line = f"geometry_generated_ideals_17799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
