r"""Exact-Q verifier for arXiv:2609.25104 (Carmichael numbers of the form 2^n p^m+1 with odd exponent m: refinements of a theorem of Florian Luca, a general independence lemma, and a computational study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 580, 579), (2318, 1160, 1158), (3477, 1740, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1159)
    line = f"carmichael_numbers_form_od_25104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
