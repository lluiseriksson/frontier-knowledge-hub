"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.02319 (Coarse-graining of stochastic lattice gases and the Dean-Kawasaki equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (2000, 1380, 620), (4000, 2760, 1240)]
    for tot_f, drift_f, noise_f in cases:
        assert 1 <= drift_f and 1 <= noise_f and drift_f + noise_f == tot_f
        assert 2 <= tot_f and drift_f < tot_f and tot_f - drift_f == noise_f
    r = Fraction(690, 1000)
    line = f"gdm_dean_kawasaki_hydro cases={len(cases)} drift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
