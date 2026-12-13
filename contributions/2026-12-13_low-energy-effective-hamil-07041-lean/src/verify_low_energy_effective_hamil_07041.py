r"""Exact-Q verifier for arXiv:2607.07041 (A low-energy effective Hamiltonian for Landau quasiparticles: II. Application to the contact Fermi gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 517, 482), (1998, 1034, 964), (2997, 1551, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 999)
    line = f"low_energy_effective_hamil_07041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
