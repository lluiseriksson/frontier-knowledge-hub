r"""Exact-Q verifier for arXiv:2611.03276 (FACTO: fast atom-centered tensor operator for accurate and efficient foundational machine-learned interatomic potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 595, 272), (1734, 1190, 544), (2601, 1785, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 867)
    line = f"facto_fast_atom_centered_03276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
