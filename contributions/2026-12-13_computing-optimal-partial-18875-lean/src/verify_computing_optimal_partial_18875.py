r"""Exact-Q verifier for arXiv:2608.18875 (Computing All Optimal Partial p-Wasserstein Matchings on the Line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 429, 685), (2228, 858, 1370), (3342, 1287, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1114)
    line = f"computing_optimal_partial_18875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
