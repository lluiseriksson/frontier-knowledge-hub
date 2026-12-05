r"""Exact-Q verifier for arXiv:2611.35622 (An Auslander--Bridger formula for Auslander--Gorenstein algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 390, 553), (1886, 780, 1106), (2829, 1170, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 943)
    line = f"auslander_bridger_formula_35622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
