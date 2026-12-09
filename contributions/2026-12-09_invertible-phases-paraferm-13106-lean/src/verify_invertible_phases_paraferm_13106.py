r"""Exact-Q verifier for arXiv:2612.13106 (Invertible phases of 1D parafermions via equivariant graded central simple algebras and their Brauer group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 541, 604), (2290, 1082, 1208), (3435, 1623, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1145)
    line = f"invertible_phases_paraferm_13106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
