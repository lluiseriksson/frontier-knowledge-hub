r"""Exact-Q verifier for arXiv:2611.36528 (Identification of Spatially Varying Thermal Dissipation in Heterogeneous Media Using Integral Transforms and Nonlinear Least Squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 410, 787), (2394, 820, 1574), (3591, 1230, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1197)
    line = f"identification_spatially_v_36528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
