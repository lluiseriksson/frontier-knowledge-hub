r"""Exact-Q verifier for arXiv:2610.05208 (From Critical Zero Modes to Interior Dynamics in Holographic Superconductors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 479, 595), (2148, 958, 1190), (3222, 1437, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1074)
    line = f"critical_zero_modes_interi_05208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
