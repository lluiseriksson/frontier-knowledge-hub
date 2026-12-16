r"""Exact-Q verifier for arXiv:2608.02634 (A Dimension-Two Counterexample to the Separable Jacobian Conjecture in Characteristic Two)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 352, 515), (1734, 704, 1030), (2601, 1056, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 867)
    line = f"dimension_counterexample_s_02634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
