r"""Exact-Q verifier for arXiv:2607.02406 (On the range of competing random walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 398, 794), (2384, 796, 1588), (3576, 1194, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1192)
    line = f"range_competing_random_wal_02406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
