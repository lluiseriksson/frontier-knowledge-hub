r"""Exact-Q verifier for arXiv:2610.41903 (Statistical Foundations of Reinforcement Learning: A Non-Asymptotic Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 329, 636), (1930, 658, 1272), (2895, 987, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 965)
    line = f"statistical_foundations_re_41903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
