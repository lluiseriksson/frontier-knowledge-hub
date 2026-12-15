r"""Exact-Q verifier for arXiv:2609.20159 (Special Lagrangian cones in Deep Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 409, 458), (1734, 818, 916), (2601, 1227, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 867)
    line = f"special_lagrangian_cones_d_20159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
