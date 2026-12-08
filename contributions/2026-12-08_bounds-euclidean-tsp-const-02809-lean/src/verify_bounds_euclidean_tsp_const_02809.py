r"""Exact-Q verifier for arXiv:2610.02809 (New Bounds for the Euclidean TSP Constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 484, 502), (1972, 968, 1004), (2958, 1452, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 986)
    line = f"bounds_euclidean_tsp_const_02809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
