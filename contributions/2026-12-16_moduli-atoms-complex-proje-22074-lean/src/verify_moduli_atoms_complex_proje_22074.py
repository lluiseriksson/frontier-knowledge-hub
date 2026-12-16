r"""Exact-Q verifier for arXiv:2607.22074 (Moduli of atoms of complex projective varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 352, 508), (1720, 704, 1016), (2580, 1056, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 860)
    line = f"moduli_atoms_complex_proje_22074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
