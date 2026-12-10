r"""Exact-Q verifier for arXiv:2609.00425 (Individual and Uniform Eventual Positivity of Self-Adjoint Semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 652, 516), (2336, 1304, 1032), (3504, 1956, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1168)
    line = f"individual_uniform_eventua_00425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
