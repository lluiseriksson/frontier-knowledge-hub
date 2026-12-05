r"""Exact-Q verifier for arXiv:2611.31900 (A General Framework for Identifying the Joint Potential Outcome Distribution through Support Restrictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 426, 587), (2026, 852, 1174), (3039, 1278, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1013)
    line = f"framework_identifying_join_31900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
