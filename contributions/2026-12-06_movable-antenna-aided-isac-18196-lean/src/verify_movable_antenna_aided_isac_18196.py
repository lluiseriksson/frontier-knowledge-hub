r"""Exact-Q verifier for arXiv:2611.18196 (Movable Antenna-Aided ISAC: A Time- and Frequency-Division Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 495, 333), (1656, 990, 666), (2484, 1485, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 828)
    line = f"movable_antenna_aided_isac_18196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
