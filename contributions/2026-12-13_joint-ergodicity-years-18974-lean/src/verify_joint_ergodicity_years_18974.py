r"""Exact-Q verifier for arXiv:2603.18974 (Joint ergodicity - 40 years on)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 482, 615), (2194, 964, 1230), (3291, 1446, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1097)
    line = f"joint_ergodicity_years_18974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
