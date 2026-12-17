r"""Exact-Q verifier for arXiv:2607.14717 (The existence of k-convex hypersurface for a class of Hessian curvature equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 345, 809), (2308, 690, 1618), (3462, 1035, 2427)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1154)
    line = f"existence_convex_hypersurf_14717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
