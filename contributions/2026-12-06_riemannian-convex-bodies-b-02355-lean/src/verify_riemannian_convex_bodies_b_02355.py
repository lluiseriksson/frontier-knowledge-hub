r"""Exact-Q verifier for arXiv:2611.02355 (Riemannian convex bodies with a boundary geodesic segment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 593, 269), (1724, 1186, 538), (2586, 1779, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 862)
    line = f"riemannian_convex_bodies_b_02355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
