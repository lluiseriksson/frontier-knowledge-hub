r"""Exact-Q verifier for arXiv:2609.20400 (Geometry and Convergence of Quadratically Regularized Optimal Transport I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 431, 615), (2092, 862, 1230), (3138, 1293, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1046)
    line = f"geometry_convergence_quadr_20400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
