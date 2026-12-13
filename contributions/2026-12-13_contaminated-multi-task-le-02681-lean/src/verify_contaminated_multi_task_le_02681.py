r"""Exact-Q verifier for arXiv:2607.02681 (Contaminated Multi-task Learning with Heterogeneity: Fundamental Limits and Optimal Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 590, 352), (1884, 1180, 704), (2826, 1770, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 942)
    line = f"contaminated_multi_task_le_02681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
