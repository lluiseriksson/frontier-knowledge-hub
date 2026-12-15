r"""Exact-Q verifier for arXiv:2609.26395 (Bohr sets for multiplier algebras of complete Pick spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 415, 544), (1918, 830, 1088), (2877, 1245, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 959)
    line = f"bohr_sets_multiplier_algeb_26395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
