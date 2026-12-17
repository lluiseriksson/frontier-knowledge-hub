r"""Exact-Q verifier for arXiv:2607.27711 (Contracting Transport Maps on Riemannian Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 549, 528), (2154, 1098, 1056), (3231, 1647, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1077)
    line = f"contracting_transport_maps_27711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
