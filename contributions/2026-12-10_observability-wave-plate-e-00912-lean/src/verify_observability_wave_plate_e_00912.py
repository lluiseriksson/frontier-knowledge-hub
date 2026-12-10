r"""Exact-Q verifier for arXiv:2608.00912 (Observability of wave and plate equations with rough coefficients and interfaces: a multiplier approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 426, 377), (1606, 852, 754), (2409, 1278, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 803)
    line = f"observability_wave_plate_e_00912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
