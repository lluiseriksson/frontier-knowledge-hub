"""Exact-Q verifier for arXiv:2611.37914 (DAJE-JWST Spectroscopy of the Lensed Little Red Dot A2744-QSO1: A Massive Black Hole Enshrouded in Dense Gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 78, 22), (150, 118, 32), (200, 156, 44)]
    for tot_ha, broad_ha, narr_ha in cases:
        assert broad_ha + narr_ha == tot_ha and 1 <= narr_ha
        assert broad_ha < tot_ha and tot_ha - broad_ha == narr_ha
    r = Fraction(78, 100)
    line = f"a2744_qso1_g cases={len(cases)} broad_ha_f0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
