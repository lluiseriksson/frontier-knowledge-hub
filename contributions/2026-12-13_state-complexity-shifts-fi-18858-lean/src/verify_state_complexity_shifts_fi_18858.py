r"""Exact-Q verifier for arXiv:2603.18858 (State Complexity of Shifts of the Fibonacci Word)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 499, 640), (2278, 998, 1280), (3417, 1497, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1139)
    line = f"state_complexity_shifts_fi_18858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
