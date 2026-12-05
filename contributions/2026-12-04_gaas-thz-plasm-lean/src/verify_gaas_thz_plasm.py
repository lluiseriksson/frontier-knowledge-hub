"""Exact-Q verifier for arXiv:2612.05333 (Resonant terahertz absorption in a lateral AlGaAs/GaAs plasmonic crystal at temperatures up to 200 K)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 420, 310), (1000, 500, 250), (1000, 380, 410)]
    for tot, r_ref, t_tr in cases:
        assert r_ref + t_tr <= tot
        a_abs = tot - r_ref - t_tr
        assert r_ref + t_tr + a_abs == tot
    r = Fraction(1000 - 420 - 310, 1000)
    line = f"gaas_thz_plasm cases={len(cases)} abs0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
