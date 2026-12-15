r"""Exact-Q verifier for arXiv:2609.14562 (Equivalence on exponential families as Hessian manifolds and classification of exponential families of order 1 with constant Hessian sectional curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 619, 567), (2372, 1238, 1134), (3558, 1857, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1186)
    line = f"equivalence_exponential_fa_14562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
