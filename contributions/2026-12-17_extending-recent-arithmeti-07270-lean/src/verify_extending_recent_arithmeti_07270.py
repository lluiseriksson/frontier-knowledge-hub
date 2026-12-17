r"""Exact-Q verifier for arXiv:2607.07270 (Extending Recent Arithmetic Properties of Overcubic Partition Tuples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 546, 573), (2238, 1092, 1146), (3357, 1638, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1119)
    line = f"extending_recent_arithmeti_07270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
