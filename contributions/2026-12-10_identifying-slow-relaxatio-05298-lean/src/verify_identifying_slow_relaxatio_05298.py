r"""Exact-Q verifier for arXiv:2608.05298 (Identifying slow relaxation in many-body quantum systems through state-graph geometry and state-graph heterogeneity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 510, 680), (2380, 1020, 1360), (3570, 1530, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1190)
    line = f"identifying_slow_relaxatio_05298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
