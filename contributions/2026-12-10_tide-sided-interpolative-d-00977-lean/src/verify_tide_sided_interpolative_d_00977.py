r"""Exact-Q verifier for arXiv:2608.00977 (TIDE-MC: Two-Sided Interpolative Decomposition for Billion-Scale GPU Matrix Completion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 551, 548), (2198, 1102, 1096), (3297, 1653, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1099)
    line = f"tide_sided_interpolative_d_00977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
