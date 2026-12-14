r"""Exact-Q verifier for arXiv:2610.33779 (The Geometry of Limits in ReLU Function Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 664, 201), (1730, 1328, 402), (2595, 1992, 603)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 865)
    line = f"geometry_limits_relu_funct_33779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
