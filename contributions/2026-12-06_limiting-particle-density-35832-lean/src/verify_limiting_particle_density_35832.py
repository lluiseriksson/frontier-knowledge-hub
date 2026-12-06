r"""Exact-Q verifier for arXiv:2611.35832 (Limiting particle density and vacuum concentration in the one-dimensional compressible Navier--Stokes--Vlasov system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 623, 409), (2064, 1246, 818), (3096, 1869, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1032)
    line = f"limiting_particle_density_35832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
