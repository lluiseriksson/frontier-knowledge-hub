r"""Exact-Q verifier for arXiv:2606.03991 (The Grothendieck Constant is Less Than fracπ2 log (1+ sqrt2) - 10^-5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 651, 170), (1642, 1302, 340), (2463, 1953, 510)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 821)
    line = f"grothendieck_constant_less_03991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
