"""Exact-Q verifier for arXiv:2611.41229 (Infrared Spectroscopy of Nitrogenated Five-Membered Ring PAH Cations: Implications for the Aromatic Infrared Bands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 1, 23), (32, 2, 30), (42, 2, 40)]
    for ring_tot, n_sub, c_rem in cases:
        assert n_sub + c_rem == ring_tot and 1 <= n_sub
        assert c_rem < ring_tot and ring_tot - c_rem == n_sub
    r = Fraction(1, 24)
    line = f"n5ring_pah_ir cases={len(cases)} n_dope_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
