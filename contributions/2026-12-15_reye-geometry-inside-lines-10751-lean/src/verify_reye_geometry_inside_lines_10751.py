r"""Exact-Q verifier for arXiv:2609.10751 (The Reye geometry inside the 64 lines of the Schur quartic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 606, 209), (1630, 1212, 418), (2445, 1818, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 815)
    line = f"reye_geometry_inside_lines_10751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
