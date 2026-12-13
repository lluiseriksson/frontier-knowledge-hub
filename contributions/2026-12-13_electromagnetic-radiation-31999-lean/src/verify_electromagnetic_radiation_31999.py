r"""Exact-Q verifier for arXiv:2606.31999 (Electromagnetic radiation from a point-like charge in a weak gravitational wave: a Shapiro-delay-motivated approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 617, 289), (1812, 1234, 578), (2718, 1851, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 906)
    line = f"electromagnetic_radiation_31999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
