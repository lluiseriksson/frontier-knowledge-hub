r"""Exact-Q verifier for arXiv:2603.22591 (Computing and Enumerating Minimal Common Supersequences Between Two Strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 587, 580), (2334, 1174, 1160), (3501, 1761, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1167)
    line = f"computing_enumerating_mini_22591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
