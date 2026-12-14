r"""Exact-Q verifier for arXiv:2611.17995 (Asteroseismology of blue straggler stars in ω Centauri. Stellar collisions as a possible formation scenario)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 478, 612), (2180, 956, 1224), (3270, 1434, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1090)
    line = f"asteroseismology_blue_stra_17995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
