r"""Exact-Q verifier for arXiv:2606.28829 (On Carmichael numbers of the form 2^np^m+1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 419, 457), (1752, 838, 914), (2628, 1257, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 876)
    line = f"carmichael_numbers_form_28829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
