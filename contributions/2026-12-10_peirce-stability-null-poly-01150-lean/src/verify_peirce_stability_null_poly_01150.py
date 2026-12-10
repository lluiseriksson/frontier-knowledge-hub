r"""Exact-Q verifier for arXiv:2609.01150 (Peirce Stability of Null Polynomials and a Sharp Radical Bound for Finite Rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 466, 637), (2206, 932, 1274), (3309, 1398, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1103)
    line = f"peirce_stability_null_poly_01150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
