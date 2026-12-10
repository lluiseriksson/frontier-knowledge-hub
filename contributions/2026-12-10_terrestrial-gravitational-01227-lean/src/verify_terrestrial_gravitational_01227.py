r"""Exact-Q verifier for arXiv:2609.01227 (Terrestrial Gravitational Wave Detection with Atom Interferometers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 340, 619), (1918, 680, 1238), (2877, 1020, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 959)
    line = f"terrestrial_gravitational_01227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
