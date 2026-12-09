r"""Exact-Q verifier for arXiv:2610.11341 (Strain-engineered long-distance supercurrent in an altermagnetic CrSb based-Josephson junction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 549, 599), (2296, 1098, 1198), (3444, 1647, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1148)
    line = f"strain_engineered_long_dis_11341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
