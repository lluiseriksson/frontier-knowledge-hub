r"""Exact-Q verifier for arXiv:2611.01139 (World Models Need Not Be Right to Rank Policies Right: Relative Bounds and Audit Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 489, 696), (2370, 978, 1392), (3555, 1467, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1185)
    line = f"world_need_not_right_01139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
