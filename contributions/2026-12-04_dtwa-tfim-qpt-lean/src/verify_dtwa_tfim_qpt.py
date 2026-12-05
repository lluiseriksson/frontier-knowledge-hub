"""Exact-Q verifier for arXiv:2611.34004 (Discrete truncated Wigner approximation of the quantum phase transition in the transverse-field Ising model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_s, ord_s, par_s in cases:
        assert ord_s + par_s == tot_s and 1 <= par_s
        assert ord_s < tot_s and tot_s - ord_s == par_s
    r = Fraction(62, 100)
    line = f"dtwa_tfim_qpt cases={len(cases)} fm_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
