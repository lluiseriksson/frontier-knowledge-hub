"""Exact-Q verifier for arXiv:2611.41313 (Developments of the EVN to optimize SKA-VLBI and ngVLA synergies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 45), (16, 120), (20, 190)]
    for stations, baselines in cases:
        assert 2 <= stations and 2 * baselines == stations * (stations - 1)
        assert stations <= baselines
    r = Fraction(45, 10)
    line = f"evn_ska_vlbi cases={len(cases)} base_per_ant0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
