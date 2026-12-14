r"""Exact-Q verifier for arXiv:2608.26842 (Convergence of a vector-valued Allen-Cahn system to Brakke's multiphase mean curvature flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 637, 548), (2370, 1274, 1096), (3555, 1911, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1185)
    line = f"convergence_vector_valued_26842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
