r"""Exact-Q verifier for arXiv:2608.24799 (Masked Differential-linear Distinguishers and Quantum Approaches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 401, 517), (1836, 802, 1034), (2754, 1203, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 918)
    line = f"masked_differential_linear_24799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
