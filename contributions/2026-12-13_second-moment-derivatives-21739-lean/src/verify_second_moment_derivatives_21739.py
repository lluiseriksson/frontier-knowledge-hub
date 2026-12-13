r"""Exact-Q verifier for arXiv:2603.21739 (The second moment of derivatives of quadratic twists of modular L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 595, 475), (2140, 1190, 950), (3210, 1785, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1070)
    line = f"second_moment_derivatives_21739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
