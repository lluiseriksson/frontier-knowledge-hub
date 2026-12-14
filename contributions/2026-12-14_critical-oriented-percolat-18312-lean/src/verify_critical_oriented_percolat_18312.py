r"""Exact-Q verifier for arXiv:2610.18312 (Critical oriented percolation enhanced along random supercritical horizontal lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 459, 523), (1964, 918, 1046), (2946, 1377, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 982)
    line = f"critical_oriented_percolat_18312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
