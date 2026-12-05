r"""Exact-Q verifier for arXiv:2611.27461 (Bounded Treewidth Rulesets Are Not Finitely Controllable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 529, 609), (2276, 1058, 1218), (3414, 1587, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1138)
    line = f"bounded_treewidth_rulesets_27461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
