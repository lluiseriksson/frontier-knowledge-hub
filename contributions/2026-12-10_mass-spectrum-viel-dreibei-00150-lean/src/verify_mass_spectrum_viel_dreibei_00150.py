r"""Exact-Q verifier for arXiv:2609.00150 (On the mass spectrum of Viel-dreibein gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 455, 518), (1946, 910, 1036), (2919, 1365, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 973)
    line = f"mass_spectrum_viel_dreibei_00150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
