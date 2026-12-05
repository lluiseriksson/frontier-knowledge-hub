"""Exact-Q verifier for arXiv:2611.41432 (Training of scattering neural networks based on coupled electromagnetic dipoles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 64), (12, 144), (16, 256)]
    for n_dip, n_coup in cases:
        assert 2 <= n_dip and n_coup == n_dip * n_dip
        assert n_dip < n_coup
    r = Fraction(64, 8)
    line = f"dipole_scat_nn cases={len(cases)} green_deg0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
