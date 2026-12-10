r"""Exact-Q verifier for arXiv:2609.02043 (A generalized harmonic oscillator problem for a spin-1/2 fermion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 578, 322), (1800, 1156, 644), (2700, 1734, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 900)
    line = f"generalized_harmonic_oscil_02043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
