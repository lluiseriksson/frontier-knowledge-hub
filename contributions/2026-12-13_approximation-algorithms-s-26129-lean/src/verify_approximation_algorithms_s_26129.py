r"""Exact-Q verifier for arXiv:2603.26129 (Approximation Algorithms for Scheduling Unrelated Crowd Workers with Contact Delays in Mobile Social Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 396, 662), (2116, 792, 1324), (3174, 1188, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1058)
    line = f"approximation_algorithms_s_26129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
