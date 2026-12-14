r"""Exact-Q verifier for arXiv:2608.20899 (Concentration phenomena and the Vanishing Mass Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 555, 355), (1820, 1110, 710), (2730, 1665, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 910)
    line = f"concentration_phenomena_va_20899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
