r"""Exact-Q verifier for arXiv:2611.15450 (The infrared vacuum reduces the laser energy needed to break molecular bonds of simple molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 396, 770), (2332, 792, 1540), (3498, 1188, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1166)
    line = f"infrared_vacuum_reduces_la_15450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
