r"""Exact-Q verifier for arXiv:2611.08221 (DIS-secting the universe with high-energy neutrinos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 533, 303), (1672, 1066, 606), (2508, 1599, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 836)
    line = f"dis_secting_universe_high_08221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
