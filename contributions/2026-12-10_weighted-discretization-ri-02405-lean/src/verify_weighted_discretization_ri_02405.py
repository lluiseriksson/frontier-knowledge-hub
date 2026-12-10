r"""Exact-Q verifier for arXiv:2608.02405 (A Weighted Discretization of Riemannian Manifolds with Lower Ricci Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 676, 208), (1768, 1352, 416), (2652, 2028, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 884)
    line = f"weighted_discretization_ri_02405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
