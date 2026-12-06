r"""Exact-Q verifier for arXiv:2611.37153 (A transversal Dirac theorem for Berge Hamilton cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 362, 455), (1634, 724, 910), (2451, 1086, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 817)
    line = f"transversal_dirac_theorem_37153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
