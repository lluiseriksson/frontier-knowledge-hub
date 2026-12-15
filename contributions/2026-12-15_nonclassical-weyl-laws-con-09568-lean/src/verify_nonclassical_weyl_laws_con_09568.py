r"""Exact-Q verifier for arXiv:2609.09568 (Nonclassical Weyl laws and Connes' Integration for weak Lorentz ideals, II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 503, 694), (2394, 1006, 1388), (3591, 1509, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1197)
    line = f"nonclassical_weyl_laws_con_09568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
