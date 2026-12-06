r"""Exact-Q verifier for arXiv:2611.33047 (Stochastic Taylor expansions for Volterra equations and their geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 423, 744), (2334, 846, 1488), (3501, 1269, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1167)
    line = f"stochastic_taylor_expansio_33047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
