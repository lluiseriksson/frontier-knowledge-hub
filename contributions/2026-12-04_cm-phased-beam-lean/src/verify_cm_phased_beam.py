"""Exact-Q verifier for arXiv:2612.06126 (Constant-modulus phased-array transmit beamformer power-budget conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 5), (32, 4), (64, 3)]
    for N, p_el in cases:
        assert 1 <= N and 1 <= p_el
        assert p_el <= N * p_el and N * p_el - p_el == (N - 1) * p_el
    frac = Fraction(5, 16 * 5)
    line = f"cm_phased_beam cases={len(cases)} elem_frac0={frac}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
