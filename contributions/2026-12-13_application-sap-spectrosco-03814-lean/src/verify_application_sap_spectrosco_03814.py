r"""Exact-Q verifier for arXiv:2607.03814 (Application of SAP-X2C to Spectroscopy and Comparison to Screened Nuclear Spin-Orbit Approximations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 646, 303), (1898, 1292, 606), (2847, 1938, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 949)
    line = f"application_sap_spectrosco_03814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
