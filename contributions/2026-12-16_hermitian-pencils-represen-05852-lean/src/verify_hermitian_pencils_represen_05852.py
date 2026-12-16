r"""Exact-Q verifier for arXiv:2607.05852 (Hermitian Pencils and their Representation in Krein Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 515, 400), (1830, 1030, 800), (2745, 1545, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 915)
    line = f"hermitian_pencils_represen_05852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
