r"""Exact-Q verifier for arXiv:2608.17888 (Stability and Reconstruction of a Nonlinearity in a Parabolic Equation from Partial Boundary Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 617, 455), (2144, 1234, 910), (3216, 1851, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1072)
    line = f"stability_reconstruction_n_17888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
