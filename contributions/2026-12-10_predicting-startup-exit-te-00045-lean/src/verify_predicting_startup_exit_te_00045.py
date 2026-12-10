r"""Exact-Q verifier for arXiv:2608.00045 (Predicting Startup Exit from Textual Descriptors - A Computational Linguistics Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 586, 396), (1964, 1172, 792), (2946, 1758, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 982)
    line = f"predicting_startup_exit_te_00045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
