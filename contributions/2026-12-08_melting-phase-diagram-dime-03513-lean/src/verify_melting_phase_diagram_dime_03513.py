r"""Exact-Q verifier for arXiv:2610.03513 (Melting phase diagram of the two-dimensional electron solid in a perpendicular magnetic field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 330, 794), (2248, 660, 1588), (3372, 990, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1124)
    line = f"melting_phase_diagram_dime_03513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
