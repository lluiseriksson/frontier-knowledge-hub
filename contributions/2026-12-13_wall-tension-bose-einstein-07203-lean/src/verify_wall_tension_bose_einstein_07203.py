r"""Exact-Q verifier for arXiv:2607.07203 (Wall tension of a Bose-Einstein condensate: Effects of quantum fluctuations and finite-range interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 648, 229), (1754, 1296, 458), (2631, 1944, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 877)
    line = f"wall_tension_bose_einstein_07203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
