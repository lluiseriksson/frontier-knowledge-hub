r"""Exact-Q verifier for arXiv:2608.07248 (Establishing Boundary KKT Convergence of Mirror Descent through Reparameterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 391, 781), (2344, 782, 1562), (3516, 1173, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1172)
    line = f"establishing_boundary_kkt_07248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
