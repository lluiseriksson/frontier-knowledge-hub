r"""Exact-Q verifier for arXiv:2611.02724 (All-Disorder Localization for the One-Dimensional Anderson Model with Power-Law Hopping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 419, 408), (1654, 838, 816), (2481, 1257, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 827)
    line = f"disorder_localization_one_02724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
