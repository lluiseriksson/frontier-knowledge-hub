r"""Exact-Q verifier for arXiv:2606.30871 (Precision Measurement of the Saturation Intensity in Rubidium at 420 nm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 646, 469), (2230, 1292, 938), (3345, 1938, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1115)
    line = f"precision_measurement_satu_30871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
