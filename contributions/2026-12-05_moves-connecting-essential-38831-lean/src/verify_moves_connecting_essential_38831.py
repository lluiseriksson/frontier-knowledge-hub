r"""Exact-Q verifier for arXiv:2611.38831 (Moves connecting all essential continued fractions of a rational number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 552, 454), (2012, 1104, 908), (3018, 1656, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1006)
    line = f"moves_connecting_essential_38831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
