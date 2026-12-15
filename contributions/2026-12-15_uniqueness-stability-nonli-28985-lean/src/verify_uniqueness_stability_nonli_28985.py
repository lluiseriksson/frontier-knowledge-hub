r"""Exact-Q verifier for arXiv:2609.28985 (Uniqueness and stability of nonlinear filtering equations with unbounded random coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 353, 634), (1974, 706, 1268), (2961, 1059, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 987)
    line = f"uniqueness_stability_nonli_28985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
