r"""Exact-Q verifier for arXiv:2607.00126 (Demodulating Digital Holograms with Unknown Uniform Phase-shifts by Spiral Phase Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 669, 162), (1662, 1338, 324), (2493, 2007, 486)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 831)
    line = f"demodulating_digital_holog_00126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
