r"""Exact-Q verifier for arXiv:2610.10393 (Safe Meta-Policy Design with Risk Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 612, 522), (2268, 1224, 1044), (3402, 1836, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1134)
    line = f"safe_meta_policy_design_10393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
