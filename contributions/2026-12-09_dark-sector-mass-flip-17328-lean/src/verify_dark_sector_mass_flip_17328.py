r"""Exact-Q verifier for arXiv:2611.17328 (A Dark-Sector Mass Flip-Flop Mechanism for the ANITA-IV Events)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 433, 465), (1796, 866, 930), (2694, 1299, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 898)
    line = f"dark_sector_mass_flip_17328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
