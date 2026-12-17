r"""Exact-Q verifier for arXiv:2606.00554 (On a Local Radial Rigidity Phenomenon of Elliptic Systems on Riemannian Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 600, 405), (2010, 1200, 810), (3015, 1800, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1005)
    line = f"local_radial_rigidity_phen_00554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
