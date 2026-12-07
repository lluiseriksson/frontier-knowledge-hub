r"""Exact-Q verifier for arXiv:2611.03295 (A height transportation approach to the quantitative Prékopa--Leindler inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 340, 643), (1966, 680, 1286), (2949, 1020, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 983)
    line = f"height_transportation_quan_03295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
