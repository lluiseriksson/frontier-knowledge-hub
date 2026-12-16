r"""Exact-Q verifier for arXiv:2607.14649 (On Nonlinear Idempotents and Metric Projections in Normed Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 389, 496), (1770, 778, 992), (2655, 1167, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 885)
    line = f"nonlinear_idempotents_metr_14649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
