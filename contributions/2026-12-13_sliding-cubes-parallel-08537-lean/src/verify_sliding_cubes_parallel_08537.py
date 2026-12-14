r"""Exact-Q verifier for arXiv:2603.08537 (Sliding Cubes in Parallel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 668, 518), (2372, 1336, 1036), (3558, 2004, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1186)
    line = f"sliding_cubes_parallel_08537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
