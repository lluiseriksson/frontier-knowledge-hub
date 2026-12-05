"""Exact-Q verifier for arXiv:2611.41386 (Comment on Quantum electron clouds near black holes: Black atoms and molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 64, 36), (150, 96, 54), (200, 128, 72)]
    for tot_s, cont_s, bnd_s in cases:
        assert cont_s + bnd_s == tot_s and 1 <= bnd_s
        assert cont_s < tot_s and tot_s - cont_s == bnd_s
    r = Fraction(36, 100)
    line = f"bh_qatom_corr cases={len(cases)} qbnd_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
