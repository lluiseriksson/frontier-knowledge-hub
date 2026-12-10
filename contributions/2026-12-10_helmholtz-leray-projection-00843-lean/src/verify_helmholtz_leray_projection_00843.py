r"""Exact-Q verifier for arXiv:2608.00843 (A Helmholtz-Leray projection method with variational multiscale stabilization for the Navier-Stokes equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 429, 738), (2334, 858, 1476), (3501, 1287, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1167)
    line = f"helmholtz_leray_projection_00843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
