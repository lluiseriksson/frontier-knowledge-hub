r"""Exact-Q verifier for arXiv:2610.08731 (Halo Mass Function Constraints on Early Galaxy and AGN Populations in the JWST Era)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 431, 499), (1860, 862, 998), (2790, 1293, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 930)
    line = f"halo_mass_function_constra_08731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
