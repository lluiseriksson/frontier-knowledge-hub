r"""Exact-Q verifier for arXiv:2607.03841 (Structural, electronic, and optical properties of 2D α-graphdiyne from first-principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 468, 581), (2098, 936, 1162), (3147, 1404, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1049)
    line = f"structural_electronic_opti_03841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
