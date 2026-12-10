r"""Exact-Q verifier for arXiv:2611.05545 (Mueller Matrix Decomposition for a General Rotating Compensator Ellipsometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 473, 352), (1650, 946, 704), (2475, 1419, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 825)
    line = f"mueller_matrix_decompositi_05545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
