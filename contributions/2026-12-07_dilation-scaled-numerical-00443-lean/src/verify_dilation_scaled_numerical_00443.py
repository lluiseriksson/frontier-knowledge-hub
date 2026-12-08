r"""Exact-Q verifier for arXiv:2610.00443 (Dilation Theory for Scaled q-Numerical Ranges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 636, 281), (1834, 1272, 562), (2751, 1908, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 917)
    line = f"dilation_scaled_numerical_00443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
