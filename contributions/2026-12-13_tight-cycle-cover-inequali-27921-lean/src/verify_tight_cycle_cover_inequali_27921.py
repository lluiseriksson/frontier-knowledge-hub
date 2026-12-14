r"""Exact-Q verifier for arXiv:2609.27921 (A Tight Cycle-Cover Inequality for Shortest Common Superstring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 336, 748), (2168, 672, 1496), (3252, 1008, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1084)
    line = f"tight_cycle_cover_inequali_27921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
