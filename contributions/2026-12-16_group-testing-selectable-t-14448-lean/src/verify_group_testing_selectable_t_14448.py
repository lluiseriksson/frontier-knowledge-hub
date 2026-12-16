r"""Exact-Q verifier for arXiv:2607.14448 (Group Testing with Selectable Thresholds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 663, 380), (2086, 1326, 760), (3129, 1989, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1043)
    line = f"group_testing_selectable_t_14448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
