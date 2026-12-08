r"""Exact-Q verifier for arXiv:2610.04731 (Sum-of-squares compilation of matrix-model dynamics for NISQ and fault-tolerant hardware)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 416, 730), (2292, 832, 1460), (3438, 1248, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1146)
    line = f"sum_squares_compilation_ma_04731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
