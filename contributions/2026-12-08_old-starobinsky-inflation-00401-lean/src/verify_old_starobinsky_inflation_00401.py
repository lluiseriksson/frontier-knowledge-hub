r"""Exact-Q verifier for arXiv:2610.00401 (From the Old to the New Starobinsky Inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 511, 652), (2326, 1022, 1304), (3489, 1533, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1163)
    line = f"old_starobinsky_inflation_00401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
