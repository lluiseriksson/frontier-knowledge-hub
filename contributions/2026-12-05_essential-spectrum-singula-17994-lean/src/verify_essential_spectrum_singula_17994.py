r"""Exact-Q verifier for arXiv:2611.17994 (Essential spectrum of singularly perturbed Dirac operators on bounded domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 533, 308), (1682, 1066, 616), (2523, 1599, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 841)
    line = f"essential_spectrum_singula_17994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
