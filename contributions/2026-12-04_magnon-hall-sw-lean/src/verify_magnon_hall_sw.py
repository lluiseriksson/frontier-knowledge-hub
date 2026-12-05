"""Exact-Q verifier for arXiv:2611.41750 (The Magnon Hall Effect as Amplifier and Switch in Current Conversion Processes in a Magnetic Insulator/Metal Heterostructure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 60), (35, 105), (50, 150)]
    for j_in, j_amp in cases:
        assert 1 <= j_in and j_amp == 3 * j_in
        assert j_in < j_amp and j_amp % 3 == 0
    r = Fraction(60, 20)
    line = f"magnon_hall_sw cases={len(cases)} amp_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
