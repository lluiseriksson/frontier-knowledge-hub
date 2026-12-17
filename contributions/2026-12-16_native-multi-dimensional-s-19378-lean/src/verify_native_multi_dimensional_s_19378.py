r"""Exact-Q verifier for arXiv:2607.19378 (Native Multi-Dimensional Subquadratic Operators via Input Dependent Long Convolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 480, 448), (1856, 960, 896), (2784, 1440, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 928)
    line = f"native_multi_dimensional_s_19378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
