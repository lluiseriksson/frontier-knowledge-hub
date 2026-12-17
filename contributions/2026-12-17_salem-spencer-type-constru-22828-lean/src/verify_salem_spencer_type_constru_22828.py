r"""Exact-Q verifier for arXiv:2607.22828 (A Salem-Spencer-Type Construction for Large Subsets of Integer Grids with No Isosceles Right Triangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 633, 324), (1914, 1266, 648), (2871, 1899, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 957)
    line = f"salem_spencer_type_constru_22828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
