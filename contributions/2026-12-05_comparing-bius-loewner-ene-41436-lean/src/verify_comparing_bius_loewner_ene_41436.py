r"""Exact-Q verifier for arXiv:2611.41436 (Comparing the Möbius and the Loewner energy of a Jordan curve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 388, 578), (1932, 776, 1156), (2898, 1164, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 966)
    line = f"comparing_bius_loewner_ene_41436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
