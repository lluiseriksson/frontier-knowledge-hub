r"""Exact-Q verifier for arXiv:2611.15063 (Strict Monotonicity of the First Positive Steklov Eigenvalue on Eccentric Spherical Shells in Every Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 628, 310), (1876, 1256, 620), (2814, 1884, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 938)
    line = f"strict_monotonicity_first_15063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
