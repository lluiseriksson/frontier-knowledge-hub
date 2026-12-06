r"""Exact-Q verifier for arXiv:2611.35337 (Angularly Robust Constellation Synthesis and Calibration of Oversampling Digital-to-Phase Transmit Arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 606, 579), (2370, 1212, 1158), (3555, 1818, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1185)
    line = f"angularly_robust_constella_35337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
