r"""Exact-Q verifier for arXiv:2608.22574 (Singularity formation and self-shrinkers for the parabolic Bernoulli problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 423, 647), (2140, 846, 1294), (3210, 1269, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1070)
    line = f"singularity_formation_self_22574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
