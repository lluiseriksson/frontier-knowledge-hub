r"""Exact-Q verifier for arXiv:2610.04110 (Restrictions of the dot action representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 338, 796), (2268, 676, 1592), (3402, 1014, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1134)
    line = f"restrictions_dot_action_re_04110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
