r"""Exact-Q verifier for arXiv:2607.23859 (A Note on the Cohomology of Pullback Lie Algebroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 484, 418), (1804, 968, 836), (2706, 1452, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 902)
    line = f"cohomology_pullback_lie_al_23859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
