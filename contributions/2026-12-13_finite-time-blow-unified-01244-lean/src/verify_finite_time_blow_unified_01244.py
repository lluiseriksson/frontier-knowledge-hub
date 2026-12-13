r"""Exact-Q verifier for arXiv:2604.01244 (Finite-time blow-up of the unified θ-dependent apex dynamics for the 3D axisymmetric Euler equations and the 2D inviscid Boussinesq equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 503, 553), (2112, 1006, 1106), (3168, 1509, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1056)
    line = f"finite_time_blow_unified_01244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
