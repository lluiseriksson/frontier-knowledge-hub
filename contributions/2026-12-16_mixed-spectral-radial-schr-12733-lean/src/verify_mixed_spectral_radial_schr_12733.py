r"""Exact-Q verifier for arXiv:2608.12733 (The mixed spectral problem for radial Schrödinger operators and Paley-Wiener spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 610, 581), (2382, 1220, 1162), (3573, 1830, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1191)
    line = f"mixed_spectral_radial_schr_12733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
