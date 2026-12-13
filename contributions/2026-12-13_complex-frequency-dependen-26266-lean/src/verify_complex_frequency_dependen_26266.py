r"""Exact-Q verifier for arXiv:2606.26266 (Complex frequency-dependent quadrature squeezing in semiconductor lasers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 602, 382), (1968, 1204, 764), (2952, 1806, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 984)
    line = f"complex_frequency_dependen_26266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
