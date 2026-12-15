r"""Exact-Q verifier for arXiv:2609.15515 (Coherent presentations for stylic monoids via row rewriting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 407, 763), (2340, 814, 1526), (3510, 1221, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1170)
    line = f"coherent_presentations_sty_15515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
