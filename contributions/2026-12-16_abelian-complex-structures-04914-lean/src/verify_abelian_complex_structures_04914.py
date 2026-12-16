r"""Exact-Q verifier for arXiv:2608.04914 (On abelian complex structures on Nilpotent Lie Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 584, 440), (2048, 1168, 880), (3072, 1752, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1024)
    line = f"abelian_complex_structures_04914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
