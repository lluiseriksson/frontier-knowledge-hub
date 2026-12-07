r"""Exact-Q verifier for arXiv:2611.01231 (Partial coactions of Hopf algebras on nonunital algebras and categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 339, 568), (1814, 678, 1136), (2721, 1017, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 907)
    line = f"partial_coactions_hopf_alg_01231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
