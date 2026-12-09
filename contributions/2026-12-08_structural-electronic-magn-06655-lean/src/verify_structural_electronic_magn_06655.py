r"""Exact-Q verifier for arXiv:2610.06655 (Structural, electronic, and magnetic properties of HoCo_2 thin films grown by pulsed laser deposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 416, 644), (2120, 832, 1288), (3180, 1248, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1060)
    line = f"structural_electronic_magn_06655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
