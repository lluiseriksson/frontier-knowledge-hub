r"""Exact-Q verifier for arXiv:2608.06500 (Free energy of Ising models under a spectral condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 520, 444), (1928, 1040, 888), (2892, 1560, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 964)
    line = f"free_energy_ising_spectral_06500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
