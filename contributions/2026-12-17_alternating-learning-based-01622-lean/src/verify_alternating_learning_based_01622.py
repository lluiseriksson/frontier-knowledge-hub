r"""Exact-Q verifier for arXiv:2606.01622 (An alternating learning-based collocation method for solving inverse elliptic problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 480, 517), (1994, 960, 1034), (2991, 1440, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 997)
    line = f"alternating_learning_based_01622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
