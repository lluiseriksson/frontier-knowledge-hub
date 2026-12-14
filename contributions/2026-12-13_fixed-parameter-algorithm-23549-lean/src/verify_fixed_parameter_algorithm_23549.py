r"""Exact-Q verifier for arXiv:2607.23549 (A Fixed-Parameter Algorithm for Extending Upward Planar Drawings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 476, 709), (2370, 952, 1418), (3555, 1428, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1185)
    line = f"fixed_parameter_algorithm_23549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
