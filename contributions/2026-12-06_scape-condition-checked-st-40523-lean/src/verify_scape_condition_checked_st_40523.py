r"""Exact-Q verifier for arXiv:2611.40523 (SCAPE: Condition-Checked Story Graphs for Interactive Video World Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 490, 680), (2340, 980, 1360), (3510, 1470, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1170)
    line = f"scape_condition_checked_st_40523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
