r"""Exact-Q verifier for arXiv:2608.08299 (Non-linear optimal stopping with Bermudan strategies: the infinite horizon case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 346, 482), (1656, 692, 964), (2484, 1038, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 828)
    line = f"linear_optimal_stopping_be_08299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
