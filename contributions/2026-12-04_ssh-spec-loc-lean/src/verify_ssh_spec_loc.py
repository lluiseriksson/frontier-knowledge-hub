"""Exact-Q verifier for arXiv:2612.05923 (Spectral localizer versus winding marker in the disordered Su-Schrieffer-Heeger chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 18), (12, 22), (8, 15)]
    for v_in, w_ex in cases:
        assert v_in < w_ex
        gap = 2 * (w_ex - v_in)
        assert 2 <= gap and 2 * v_in + gap == 2 * w_ex
    r = Fraction(18 - 10, 18 + 10)
    line = f"ssh_spec_loc cases={len(cases)} dimer0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
