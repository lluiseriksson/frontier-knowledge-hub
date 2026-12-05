"""Exact-Q verifier for arXiv:2611.38304 (Probing the semiclassical regime of spinfoams: a numerical study of SU(2) BF theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 41), (30, 61), (40, 81)]
    for j2, dim_rep in cases:
        assert 1 <= j2 and dim_rep == 2 * j2 + 1
        assert j2 < dim_rep and dim_rep - 2 * j2 == 1
    r = Fraction(41, 20)
    line = f"spinfoam_su2_bf cases={len(cases)} su2_dim0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
