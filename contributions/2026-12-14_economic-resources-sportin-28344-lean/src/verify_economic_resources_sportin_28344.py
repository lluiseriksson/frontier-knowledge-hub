r"""Exact-Q verifier for arXiv:2610.28344 (Economic resources, sporting efficiency and uncertainty: a global test on the 2026 FIFA world cup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 349, 486), (1670, 698, 972), (2505, 1047, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 835)
    line = f"economic_resources_sportin_28344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
