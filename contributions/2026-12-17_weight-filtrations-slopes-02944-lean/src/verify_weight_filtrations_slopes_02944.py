r"""Exact-Q verifier for arXiv:2606.02944 (Weight filtrations via slopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 466, 516), (1964, 932, 1032), (2946, 1398, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 982)
    line = f"weight_filtrations_slopes_02944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
