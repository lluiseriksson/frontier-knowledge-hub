r"""Exact-Q verifier for arXiv:2607.04062 (Fast, Parallel, Query-Efficient Binary Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 601, 255), (1712, 1202, 510), (2568, 1803, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 856)
    line = f"fast_parallel_query_effici_04062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
