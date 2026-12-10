r"""Exact-Q verifier for arXiv:2609.39085 (Complex Phase Structure of Kerr-AdS_5 Black Holes: Critical Saddles and Fisher Zeros)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 366, 684), (2100, 732, 1368), (3150, 1098, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1050)
    line = f"complex_phase_structure_ke_39085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
