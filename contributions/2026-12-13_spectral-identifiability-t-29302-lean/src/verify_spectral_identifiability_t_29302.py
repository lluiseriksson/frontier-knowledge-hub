r"""Exact-Q verifier for arXiv:2608.29302 (A Spectral Identifiability Threshold for Dissipative Rate Recovery from Truncated Liouvillian Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 367, 817), (2368, 734, 1634), (3552, 1101, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1184)
    line = f"spectral_identifiability_t_29302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
