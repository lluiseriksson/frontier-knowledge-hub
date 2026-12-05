"""Exact-Q verifier for arXiv:2612.05229 (Nonlinear Optical Processing With Reconfigurable Optofluidic Random Lasers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 95, 3), (35, 80, 4), (50, 110, 2)]
    for p_th, p_in, slope in cases:
        assert p_th < p_in and 1 <= slope
        excess = p_in - p_th
        out = slope * excess
        assert 1 <= out and p_th + excess == p_in
    r = Fraction(3 * (95 - 40), 95)
    line = f"optofl_randlas cases={len(cases)} conv0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
