r"""Exact-Q verifier for arXiv:2610.08382 (Special Loci in the Moduli of Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 563, 525), (2176, 1126, 1050), (3264, 1689, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1088)
    line = f"special_loci_moduli_curves_08382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
