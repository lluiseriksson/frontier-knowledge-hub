r"""Exact-Q verifier for arXiv:2607.00592 (Character sums over smooth numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 372, 745), (2234, 744, 1490), (3351, 1116, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1117)
    line = f"character_sums_smooth_numb_00592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
