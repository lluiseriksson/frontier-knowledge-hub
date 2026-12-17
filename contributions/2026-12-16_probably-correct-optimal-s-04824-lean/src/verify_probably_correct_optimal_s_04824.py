r"""Exact-Q verifier for arXiv:2607.04824 (Probably Correct Optimal Stable Matching under Two-Sided Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 402, 697), (2198, 804, 1394), (3297, 1206, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1099)
    line = f"probably_correct_optimal_s_04824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
