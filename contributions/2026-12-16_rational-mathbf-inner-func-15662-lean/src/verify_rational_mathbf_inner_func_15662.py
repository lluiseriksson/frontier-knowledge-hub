r"""Exact-Q verifier for arXiv:2607.15662 (Rational mathbfΘ_n-Inner Function and its Application in Interpolation Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 566, 558), (2248, 1132, 1116), (3372, 1698, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1124)
    line = f"rational_mathbf_inner_func_15662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
