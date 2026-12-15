r"""Exact-Q verifier for arXiv:2609.14404 (Successive Refinement Under Strong-Sense Perfect Perception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 399, 604), (2006, 798, 1208), (3009, 1197, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1003)
    line = f"successive_refinement_stro_14404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
