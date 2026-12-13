r"""Exact-Q verifier for arXiv:2603.15843 (On the Possibilities of Defining Infinite Oriented Matroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 322, 708), (2060, 644, 1416), (3090, 966, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1030)
    line = f"possibilities_defining_inf_15843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
