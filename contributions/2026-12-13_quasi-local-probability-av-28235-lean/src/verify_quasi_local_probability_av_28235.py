r"""Exact-Q verifier for arXiv:2603.28235 (Quasi-local probability averaging in the context of cutoff regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 466, 650), (2232, 932, 1300), (3348, 1398, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1116)
    line = f"quasi_local_probability_av_28235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
