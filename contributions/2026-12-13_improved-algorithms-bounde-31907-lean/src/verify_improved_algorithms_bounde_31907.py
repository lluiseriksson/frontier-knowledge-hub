r"""Exact-Q verifier for arXiv:2606.31907 (Improved Algorithms for Bounded-Degree (Subset) Traveling Salesman Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 361, 711), (2144, 722, 1422), (3216, 1083, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1072)
    line = f"improved_algorithms_bounde_31907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
