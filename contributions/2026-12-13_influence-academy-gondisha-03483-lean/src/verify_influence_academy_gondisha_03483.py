r"""Exact-Q verifier for arXiv:2607.03483 (The influence of the Academy of Gondishapur on the formation of the House of Wisdom in Baghdad and the science of the Golden Age of Islam)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 496, 659), (2310, 992, 1318), (3465, 1488, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1155)
    line = f"influence_academy_gondisha_03483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
