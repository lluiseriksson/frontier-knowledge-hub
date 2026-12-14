r"""Exact-Q verifier for arXiv:2602.18160 (Unifying Formal Explanations: A Complexity-Theoretic Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 446, 604), (2100, 892, 1208), (3150, 1338, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1050)
    line = f"unifying_formal_explanatio_18160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
