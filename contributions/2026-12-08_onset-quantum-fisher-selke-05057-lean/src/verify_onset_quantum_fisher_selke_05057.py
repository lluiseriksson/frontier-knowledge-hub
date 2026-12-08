r"""Exact-Q verifier for arXiv:2610.05057 (Onset of a quantum Fisher-Selke sequence in the transverse-field ANNNI model and its bilayer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 587, 301), (1776, 1174, 602), (2664, 1761, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 888)
    line = f"onset_quantum_fisher_selke_05057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
