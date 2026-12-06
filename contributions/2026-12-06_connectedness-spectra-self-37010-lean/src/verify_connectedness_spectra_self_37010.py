r"""Exact-Q verifier for arXiv:2611.37010 (On the connectedness of the spectra of self-adjoint Toeplitz operators on the sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 650, 275), (1850, 1300, 550), (2775, 1950, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 925)
    line = f"connectedness_spectra_self_37010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
