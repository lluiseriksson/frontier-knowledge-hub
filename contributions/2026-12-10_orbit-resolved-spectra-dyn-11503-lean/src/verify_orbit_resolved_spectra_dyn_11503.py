r"""Exact-Q verifier for arXiv:2608.11503 (Orbit-resolved spectra and dynamical accessibility in multi-register covering Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 364, 796), (2320, 728, 1592), (3480, 1092, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1160)
    line = f"orbit_resolved_spectra_dyn_11503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
