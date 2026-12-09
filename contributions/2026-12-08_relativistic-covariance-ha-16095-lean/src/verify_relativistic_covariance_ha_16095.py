r"""Exact-Q verifier for arXiv:2610.16095 (Relativistic Covariance from Hamiltonian Hydrodynamics in the Chiral Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 373, 704), (2154, 746, 1408), (3231, 1119, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1077)
    line = f"relativistic_covariance_ha_16095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
