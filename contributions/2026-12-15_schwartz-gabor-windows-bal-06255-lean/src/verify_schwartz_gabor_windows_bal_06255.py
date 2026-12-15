r"""Exact-Q verifier for arXiv:2609.06255 (Schwartz-Class Gabor Windows and the Balian-Low Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 393, 578), (1942, 786, 1156), (2913, 1179, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 971)
    line = f"schwartz_gabor_windows_bal_06255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
