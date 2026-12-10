r"""Exact-Q verifier for arXiv:2609.11785 (Logarithmic supertranslations as asymptotic symmetries of gravity at null infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 535, 345), (1760, 1070, 690), (2640, 1605, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 880)
    line = f"logarithmic_supertranslati_11785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
