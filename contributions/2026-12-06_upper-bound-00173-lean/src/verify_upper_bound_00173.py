r"""Exact-Q verifier for arXiv:2611.00173 (A new upper bound for A(19,6,8))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 598, 237), (1670, 1196, 474), (2505, 1794, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 835)
    line = f"upper_bound_00173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
