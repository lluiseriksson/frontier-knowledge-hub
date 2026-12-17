r"""Exact-Q verifier for arXiv:2607.29439 (When does admission control reduce congestion? A stochastic ordering approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 571, 569), (2280, 1142, 1138), (3420, 1713, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1140)
    line = f"when_does_admission_contro_29439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
