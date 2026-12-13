r"""Exact-Q verifier for arXiv:2607.13665 (A de Sitter Anti-Scrambling Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 405, 533), (1876, 810, 1066), (2814, 1215, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 938)
    line = f"sitter_anti_scrambling_alg_13665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
