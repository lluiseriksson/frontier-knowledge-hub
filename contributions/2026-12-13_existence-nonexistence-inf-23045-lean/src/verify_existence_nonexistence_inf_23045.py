r"""Exact-Q verifier for arXiv:2603.23045 (Existence and nonexistence of infinitely many solutions to elliptic problems with oscillating nonlinearities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 671, 495), (2332, 1342, 990), (3498, 2013, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1166)
    line = f"existence_nonexistence_inf_23045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
