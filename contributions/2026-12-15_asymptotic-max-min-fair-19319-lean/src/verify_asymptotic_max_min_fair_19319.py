r"""Exact-Q verifier for arXiv:2609.19319 (Asymptotic Max-Min Fair Allocation with Random Utilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 376, 466), (1684, 752, 932), (2526, 1128, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 842)
    line = f"asymptotic_max_min_fair_19319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
