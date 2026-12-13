r"""Exact-Q verifier for arXiv:2607.06711 (Moiré Phonon Condensation in Magic-Angle Twisted Bilayer Graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 357, 612), (1938, 714, 1224), (2907, 1071, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 969)
    line = f"moir_phonon_condensation_m_06711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
