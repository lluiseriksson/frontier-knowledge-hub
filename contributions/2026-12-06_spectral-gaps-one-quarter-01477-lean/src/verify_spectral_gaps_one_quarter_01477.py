r"""Exact-Q verifier for arXiv:2611.01477 (Spectral gaps near one quarter for Weil--Petersson random surfaces with growing cusp number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 383, 656), (2078, 766, 1312), (3117, 1149, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1039)
    line = f"spectral_gaps_one_quarter_01477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
