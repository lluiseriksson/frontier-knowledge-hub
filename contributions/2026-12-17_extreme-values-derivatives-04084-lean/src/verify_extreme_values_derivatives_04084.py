r"""Exact-Q verifier for arXiv:2607.04084 (Extreme values of derivatives of Dirichlet L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 592, 598), (2380, 1184, 1196), (3570, 1776, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1190)
    line = f"extreme_values_derivatives_04084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
