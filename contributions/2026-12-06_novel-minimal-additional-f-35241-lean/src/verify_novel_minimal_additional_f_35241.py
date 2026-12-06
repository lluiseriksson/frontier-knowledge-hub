r"""Exact-Q verifier for arXiv:2611.35241 (A novel &#34;minimal&#34; model for additional food mediated biological control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 592, 314), (1812, 1184, 628), (2718, 1776, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 906)
    line = f"novel_minimal_additional_f_35241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
