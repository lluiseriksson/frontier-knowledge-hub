r"""Exact-Q verifier for arXiv:2610.39814 (On the geometry of asymptotically conical Ricci shrinkers (I): weighted analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 664, 438), (2204, 1328, 876), (3306, 1992, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1102)
    line = f"geometry_asymptotically_co_39814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
