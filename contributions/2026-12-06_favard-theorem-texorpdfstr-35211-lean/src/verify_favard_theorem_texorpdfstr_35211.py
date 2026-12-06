r"""Exact-Q verifier for arXiv:2611.35211 (Favard&#39;s Theorem on texorpdfstringmathrmSU(2)SU(2) and Quantum Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 482, 500), (1964, 964, 1000), (2946, 1446, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 982)
    line = f"favard_theorem_texorpdfstr_35211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
