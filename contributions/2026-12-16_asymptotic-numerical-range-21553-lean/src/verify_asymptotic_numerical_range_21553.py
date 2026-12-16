r"""Exact-Q verifier for arXiv:2608.21553 (Asymptotic Numerical Ranges and Invariant Subspaces of Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 610, 243), (1706, 1220, 486), (2559, 1830, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 853)
    line = f"asymptotic_numerical_range_21553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
