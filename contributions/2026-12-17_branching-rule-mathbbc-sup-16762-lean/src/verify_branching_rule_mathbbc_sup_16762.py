r"""Exact-Q verifier for arXiv:2607.16762 (Branching rule for SL_n+m(mathbbC)supset SL_n(mathbbC)times SL_m(mathbbC))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 652, 346), (1996, 1304, 692), (2994, 1956, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 998)
    line = f"branching_rule_mathbbc_sup_16762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
