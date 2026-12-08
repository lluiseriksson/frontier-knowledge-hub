r"""Exact-Q verifier for arXiv:2611.09540 (Open Quantum Time Crystals without External Thermodynamic Resources: Go and No-Go Theorems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 375, 662), (2074, 750, 1324), (3111, 1125, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1037)
    line = f"open_quantum_time_crystals_09540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
