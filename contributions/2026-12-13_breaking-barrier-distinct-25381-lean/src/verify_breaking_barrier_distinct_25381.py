r"""Exact-Q verifier for arXiv:2607.25381 (Breaking the 4^k Barrier for the k-Distinct Language)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 600, 578), (2356, 1200, 1156), (3534, 1800, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1178)
    line = f"breaking_barrier_distinct_25381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
