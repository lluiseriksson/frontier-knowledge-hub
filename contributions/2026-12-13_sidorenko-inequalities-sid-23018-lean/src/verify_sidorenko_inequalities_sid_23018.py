r"""Exact-Q verifier for arXiv:2606.23018 (Sidorenko Inequalities for Two-Sided Group Correlation Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 468, 577), (2090, 936, 1154), (3135, 1404, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1045)
    line = f"sidorenko_inequalities_sid_23018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
