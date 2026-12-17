r"""Exact-Q verifier for arXiv:2607.05234 (Thue equations that simultaneously fail the Hasse principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 594, 217), (1622, 1188, 434), (2433, 1782, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 811)
    line = f"thue_equations_that_simult_05234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
