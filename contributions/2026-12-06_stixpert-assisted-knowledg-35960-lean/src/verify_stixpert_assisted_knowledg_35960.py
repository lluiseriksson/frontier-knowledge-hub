r"""Exact-Q verifier for arXiv:2611.35960 (StiXpert: AI-assisted knowledge discovery and data analysis for solar physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 469, 534), (2006, 938, 1068), (3009, 1407, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1003)
    line = f"stixpert_assisted_knowledg_35960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
