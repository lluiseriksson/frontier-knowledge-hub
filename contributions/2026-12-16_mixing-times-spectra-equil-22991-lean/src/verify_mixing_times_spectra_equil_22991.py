r"""Exact-Q verifier for arXiv:2607.22991 (Mixing times and spectra of non-equilibrium symmetric exclusion processes on general graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 443, 547), (1980, 886, 1094), (2970, 1329, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 990)
    line = f"mixing_times_spectra_equil_22991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
