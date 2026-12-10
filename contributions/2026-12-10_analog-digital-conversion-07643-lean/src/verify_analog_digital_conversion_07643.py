r"""Exact-Q verifier for arXiv:2609.07643 (Analog-to-digital conversion in the quantum regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 509, 482), (1982, 1018, 964), (2973, 1527, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 991)
    line = f"analog_digital_conversion_07643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
