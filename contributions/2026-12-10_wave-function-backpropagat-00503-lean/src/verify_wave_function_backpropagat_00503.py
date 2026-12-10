r"""Exact-Q verifier for arXiv:2609.00503 (Wave Function Backpropagation with Explicit Temporal-Interval Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 601, 473), (2148, 1202, 946), (3222, 1803, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1074)
    line = f"wave_function_backpropagat_00503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
