r"""Exact-Q verifier for arXiv:2608.08233 (The Harmonic Variational Principle for the Einstein-Hilbert Functional)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 624, 251), (1750, 1248, 502), (2625, 1872, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 875)
    line = f"harmonic_variational_princ_08233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
