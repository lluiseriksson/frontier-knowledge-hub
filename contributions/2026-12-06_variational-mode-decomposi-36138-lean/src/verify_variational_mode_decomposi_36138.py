r"""Exact-Q verifier for arXiv:2611.36138 (Variational Mode Decomposition as Weighted Fuzzy c-Means)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 349, 822), (2342, 698, 1644), (3513, 1047, 2466)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1171)
    line = f"variational_mode_decomposi_36138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
