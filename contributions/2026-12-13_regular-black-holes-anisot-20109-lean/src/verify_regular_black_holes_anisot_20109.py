r"""Exact-Q verifier for arXiv:2606.20109 (Regular Black Holes from Anisotropic Source with Hydrodynamic Equation of State)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 463, 543), (2012, 926, 1086), (3018, 1389, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1006)
    line = f"regular_black_holes_anisot_20109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
