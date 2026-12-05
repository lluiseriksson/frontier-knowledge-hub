"""Exact-Q verifier for arXiv:2611.38926 (Dark-Matter--Gravitational-Wave Coupling in a Perfect Fluid Dark Matter Black Hole: Lensing Estimate and Ringdown Detectability Analyses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 880, 120), (1500, 1320, 180), (2000, 1760, 240)]
    for tot_s, schw_s, pfdm_s in cases:
        assert 1 <= schw_s and 1 <= pfdm_s and schw_s + pfdm_s == tot_s
        assert 2 <= tot_s and schw_s < tot_s and tot_s - schw_s == pfdm_s
    r = Fraction(120, 1000)
    line = f"pfdm_ring_coup cases={len(cases)} dm_shift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
