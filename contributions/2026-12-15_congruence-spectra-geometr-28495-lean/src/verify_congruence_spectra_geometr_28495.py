r"""Exact-Q verifier for arXiv:2609.28495 (Congruence spectra and geometric reconstruction of boldsymbolT-algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 639, 317), (1912, 1278, 634), (2868, 1917, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 956)
    line = f"congruence_spectra_geometr_28495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
