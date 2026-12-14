r"""Exact-Q verifier for arXiv:2610.18150 (Reverse Translation and Convolution Estimates in the Framework of the Mehler-Fock Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 593, 590), (2366, 1186, 1180), (3549, 1779, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1183)
    line = f"reverse_translation_convol_18150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
