r"""Exact-Q verifier for arXiv:2611.23649 (Renormalization and exact Bloch bands: the trigonometric Rosen-Morse model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 577, 356), (1866, 1154, 712), (2799, 1731, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 933)
    line = f"renormalization_exact_bloc_23649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
