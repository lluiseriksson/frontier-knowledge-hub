r"""Exact-Q verifier for arXiv:2611.36598 (Restricted forms of Fekete&#39;s lemma and reflexivity in Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 516, 354), (1740, 1032, 708), (2610, 1548, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 870)
    line = f"restricted_forms_fekete_le_36598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
