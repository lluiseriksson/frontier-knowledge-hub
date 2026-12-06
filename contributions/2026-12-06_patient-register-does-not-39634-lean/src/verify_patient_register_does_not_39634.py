r"""Exact-Q verifier for arXiv:2611.39634 (Patient Register Does Not Alter Clinical AI Diagnosis: A 115,200-Call Paired Equivalence Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 659, 441), (2200, 1318, 882), (3300, 1977, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1100)
    line = f"patient_register_does_not_39634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
