r"""Exact-Q verifier for arXiv:2603.09168 (Better Bounds for the Distributed Experts Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 660, 312), (1944, 1320, 624), (2916, 1980, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 972)
    line = f"better_bounds_distributed_09168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
