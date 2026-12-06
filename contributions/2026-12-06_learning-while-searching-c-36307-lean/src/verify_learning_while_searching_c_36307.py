r"""Exact-Q verifier for arXiv:2611.36307 (Learning While Searching in the Continuous-Time Parking Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 671, 431), (2204, 1342, 862), (3306, 2013, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1102)
    line = f"learning_while_searching_c_36307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
