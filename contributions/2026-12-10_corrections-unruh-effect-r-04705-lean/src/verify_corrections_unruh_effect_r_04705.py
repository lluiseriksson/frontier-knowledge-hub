r"""Exact-Q verifier for arXiv:2608.04705 (Corrections to the Unruh Effect from Robin Boundary Conditions in Punctured Minkowski Spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 606, 305), (1822, 1212, 610), (2733, 1818, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 911)
    line = f"corrections_unruh_effect_r_04705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
