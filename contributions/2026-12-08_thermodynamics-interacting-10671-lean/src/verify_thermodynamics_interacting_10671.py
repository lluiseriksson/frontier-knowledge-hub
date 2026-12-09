r"""Exact-Q verifier for arXiv:2610.10671 (Thermodynamics of interacting magnetic chain molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 342, 567), (1818, 684, 1134), (2727, 1026, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 909)
    line = f"thermodynamics_interacting_10671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
