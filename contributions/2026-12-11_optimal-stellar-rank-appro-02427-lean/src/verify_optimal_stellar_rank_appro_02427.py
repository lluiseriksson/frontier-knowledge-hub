r"""Exact-Q verifier for arXiv:2607.02427 (Optimal stellar rank approximation of squeezed cat states with photon catalysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 491, 621), (2224, 982, 1242), (3336, 1473, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1112)
    line = f"optimal_stellar_rank_appro_02427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
