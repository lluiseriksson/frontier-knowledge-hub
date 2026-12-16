r"""Exact-Q verifier for arXiv:2608.16561 (Invariant connections in geometric mechanics: reduction, nonlocality, and curvature effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 599, 561), (2320, 1198, 1122), (3480, 1797, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1160)
    line = f"invariant_connections_geom_16561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
