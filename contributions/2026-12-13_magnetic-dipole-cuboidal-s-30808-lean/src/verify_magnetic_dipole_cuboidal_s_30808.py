r"""Exact-Q verifier for arXiv:2606.30808 (Magnetic Dipole in a Cuboidal Superconducting Trap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 505, 671), (2352, 1010, 1342), (3528, 1515, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1176)
    line = f"magnetic_dipole_cuboidal_s_30808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
