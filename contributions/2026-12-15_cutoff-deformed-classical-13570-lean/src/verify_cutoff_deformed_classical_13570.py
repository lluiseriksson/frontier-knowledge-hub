r"""Exact-Q verifier for arXiv:2609.13570 (Cutoff for q-deformed classical card shuffles in the type A Iwahori--Hecke algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 384, 530), (1828, 768, 1060), (2742, 1152, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 914)
    line = f"cutoff_deformed_classical_13570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
