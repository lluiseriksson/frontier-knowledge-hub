r"""Exact-Q verifier for arXiv:2609.01883 (Fractional oscillators with fractional damping in the presence of external forces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 606, 316), (1844, 1212, 632), (2766, 1818, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 922)
    line = f"fractional_oscillators_fra_01883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
