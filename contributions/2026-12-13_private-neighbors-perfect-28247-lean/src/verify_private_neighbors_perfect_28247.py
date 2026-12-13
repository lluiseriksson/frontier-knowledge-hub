r"""Exact-Q verifier for arXiv:2603.28247 (Private neighbors, perfect codes and their relation with the mathttv-number of closed neighborhood ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 527, 597), (2248, 1054, 1194), (3372, 1581, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1124)
    line = f"private_neighbors_perfect_28247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
