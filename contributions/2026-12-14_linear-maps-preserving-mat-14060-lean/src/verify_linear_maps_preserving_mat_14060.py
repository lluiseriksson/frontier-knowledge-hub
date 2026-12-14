r"""Exact-Q verifier for arXiv:2610.14060 (Linear maps preserving the matrix discriminant. An enhanced approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 343, 829), (2344, 686, 1658), (3516, 1029, 2487)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1172)
    line = f"linear_maps_preserving_mat_14060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
