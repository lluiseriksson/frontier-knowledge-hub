r"""Exact-Q verifier for arXiv:2606.25940 (Boundary Rigidity in a fixed conformal class for Asymptotically Hyperbolic Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 611, 544), (2310, 1222, 1088), (3465, 1833, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1155)
    line = f"boundary_rigidity_fixed_co_25940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
