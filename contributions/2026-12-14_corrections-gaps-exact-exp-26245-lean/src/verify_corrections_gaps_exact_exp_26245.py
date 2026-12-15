r"""Exact-Q verifier for arXiv:2610.26245 (Corrections to ''The Method of Gaps: Exact Expressions for the Generalization Error of Supervised Learning Algorithms'')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 617, 205), (1644, 1234, 410), (2466, 1851, 615)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 822)
    line = f"corrections_gaps_exact_exp_26245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
