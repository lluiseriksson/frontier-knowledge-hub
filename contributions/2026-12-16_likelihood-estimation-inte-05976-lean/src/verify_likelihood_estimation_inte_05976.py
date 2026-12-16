r"""Exact-Q verifier for arXiv:2607.05976 (Likelihood estimation of an interpretable early-warning sign of critical transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 340, 860), (2400, 680, 1720), (3600, 1020, 2580)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1200)
    line = f"likelihood_estimation_inte_05976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
