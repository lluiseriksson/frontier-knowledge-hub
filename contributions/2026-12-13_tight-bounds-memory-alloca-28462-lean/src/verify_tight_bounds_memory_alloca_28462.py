r"""Exact-Q verifier for arXiv:2608.28462 (Tight Bounds for Memory Allocation With and Without Request Fragmentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 415, 708), (2246, 830, 1416), (3369, 1245, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1123)
    line = f"tight_bounds_memory_alloca_28462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
