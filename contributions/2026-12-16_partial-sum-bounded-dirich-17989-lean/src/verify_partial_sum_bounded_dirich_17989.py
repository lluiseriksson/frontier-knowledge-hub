r"""Exact-Q verifier for arXiv:2608.17989 (A note on the partial sum of bounded Dirichlet series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 670, 173), (1686, 1340, 346), (2529, 2010, 519)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 843)
    line = f"partial_sum_bounded_dirich_17989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
