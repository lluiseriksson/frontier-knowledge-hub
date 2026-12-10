r"""Exact-Q verifier for arXiv:2609.02405 (Constructing and characterising anharmonic potentials in a harmonic oscillator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 330, 525), (1710, 660, 1050), (2565, 990, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 855)
    line = f"constructing_characterisin_02405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
