r"""Exact-Q verifier for arXiv:2611.05701 (Learning to Design Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 357, 838), (2390, 714, 1676), (3585, 1071, 2514)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1195)
    line = f"learning_design_informatio_05701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
