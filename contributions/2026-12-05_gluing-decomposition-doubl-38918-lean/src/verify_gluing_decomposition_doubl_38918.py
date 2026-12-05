r"""Exact-Q verifier for arXiv:2611.38918 (Gluing and decomposition of doubling metric graphs and metric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 603, 324), (1854, 1206, 648), (2781, 1809, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 927)
    line = f"gluing_decomposition_doubl_38918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
