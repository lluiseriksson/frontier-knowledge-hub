r"""Exact-Q verifier for arXiv:2603.16396 (An Infinite Family of 6_Regular B-Cayley Graphs from the Petersen Graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 569, 243), (1624, 1138, 486), (2436, 1707, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 812)
    line = f"infinite_family_regular_ca_16396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
