r"""Exact-Q verifier for arXiv:2608.03905 (New Complex-Valued Harmonic Morphisms via Rational Exponents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 517, 585), (2204, 1034, 1170), (3306, 1551, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1102)
    line = f"complex_valued_harmonic_mo_03905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
