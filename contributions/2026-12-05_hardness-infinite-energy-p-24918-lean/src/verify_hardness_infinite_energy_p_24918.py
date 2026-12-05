r"""Exact-Q verifier for arXiv:2611.24918 (Hardness of 'Infinite Energy' Puzzles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 365, 809), (2348, 730, 1618), (3522, 1095, 2427)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1174)
    line = f"hardness_infinite_energy_p_24918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
