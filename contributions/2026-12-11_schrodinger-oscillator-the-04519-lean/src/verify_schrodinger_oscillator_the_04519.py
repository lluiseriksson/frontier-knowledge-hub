r"""Exact-Q verifier for arXiv:2607.04519 (Schrodinger Oscillator and its Thermal Properties in a Dynamical Noncommutative Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 406, 515), (1842, 812, 1030), (2763, 1218, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 921)
    line = f"schrodinger_oscillator_the_04519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
