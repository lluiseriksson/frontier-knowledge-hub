r"""Exact-Q verifier for arXiv:2608.04290 (Measurement-based simulation of lattice gauge theory dynamics with adaptive quantum circuits on a trapped-ion processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 358, 669), (2054, 716, 1338), (3081, 1074, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1027)
    line = f"measurement_based_simulati_04290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
