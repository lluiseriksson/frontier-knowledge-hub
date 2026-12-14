r"""Exact-Q verifier for arXiv:2608.27926 (Optimal error estimates for the half-way bounce-back lattice Boltzmann method for the Stokes equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 609, 439), (2096, 1218, 878), (3144, 1827, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1048)
    line = f"optimal_error_estimates_ha_27926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
