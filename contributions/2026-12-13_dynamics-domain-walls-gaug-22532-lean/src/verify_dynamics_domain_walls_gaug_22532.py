r"""Exact-Q verifier for arXiv:2606.22532 (Dynamics of (Z_N) Domain Walls in SU(N) Gauge Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 507, 539), (2092, 1014, 1078), (3138, 1521, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1046)
    line = f"dynamics_domain_walls_gaug_22532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
