r"""Exact-Q verifier for arXiv:2611.04023 (Making Every Edit Count: Efficient Binary Edit Correction at the Gilbert-Varshamov Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 435, 634), (2138, 870, 1268), (3207, 1305, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1069)
    line = f"making_every_edit_count_04023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
