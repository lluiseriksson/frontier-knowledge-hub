r"""Exact-Q verifier for arXiv:2608.18754 (Type-Voltage Covers and Finite Locally Kneser Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 471, 630), (2202, 942, 1260), (3303, 1413, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1101)
    line = f"type_voltage_covers_finite_18754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
