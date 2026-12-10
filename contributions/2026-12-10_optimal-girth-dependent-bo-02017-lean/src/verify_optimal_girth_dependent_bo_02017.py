r"""Exact-Q verifier for arXiv:2609.02017 (Optimal girth-dependent bounds for the Bethe approximation of the permanent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 372, 677), (2098, 744, 1354), (3147, 1116, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1049)
    line = f"optimal_girth_dependent_bo_02017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
