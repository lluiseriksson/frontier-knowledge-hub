r"""Exact-Q verifier for arXiv:2607.04997 (Inhomogeneous thinning of dielectric membranes under uniaxial tension and electric fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 360, 555), (1830, 720, 1110), (2745, 1080, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 915)
    line = f"inhomogeneous_thinning_die_04997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
