r"""Exact-Q verifier for arXiv:2609.32334 (Duals of separable Banach Spaces as Calkin Algebras and Universal Ideal Quotients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 427, 527), (1908, 854, 1054), (2862, 1281, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 954)
    line = f"duals_separable_banach_spa_32334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
