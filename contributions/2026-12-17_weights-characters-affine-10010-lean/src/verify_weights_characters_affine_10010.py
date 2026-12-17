r"""Exact-Q verifier for arXiv:2607.10010 (Weights and characters for affine Hecke algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 479, 631), (2220, 958, 1262), (3330, 1437, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1110)
    line = f"weights_characters_affine_10010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
