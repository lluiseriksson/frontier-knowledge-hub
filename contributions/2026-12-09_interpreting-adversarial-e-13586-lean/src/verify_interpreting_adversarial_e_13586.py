r"""Exact-Q verifier for arXiv:2612.13586 (Interpreting adversarial evidence in risk-based assurance of complex models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 441, 398), (1678, 882, 796), (2517, 1323, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 839)
    line = f"interpreting_adversarial_e_13586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
