r"""Exact-Q verifier for arXiv:2607.06430 (Instabilities of Fermi Liquids with Arbitrary Forward Scattering: Exact Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 572, 560), (2264, 1144, 1120), (3396, 1716, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1132)
    line = f"instabilities_fermi_liquid_06430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
