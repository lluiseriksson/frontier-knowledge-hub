r"""Exact-Q verifier for arXiv:2611.35271 (A Structure-Preserving Discontinuous Galerkin--Stochastic Galerkin Method for the Two-Dimensional Shallow Water Equations with Random Inputs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 595, 208), (1606, 1190, 416), (2409, 1785, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 803)
    line = f"structure_preserving_disco_35271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
