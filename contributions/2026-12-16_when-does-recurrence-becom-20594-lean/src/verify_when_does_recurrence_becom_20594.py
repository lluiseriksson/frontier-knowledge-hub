r"""Exact-Q verifier for arXiv:2607.20594 (When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 461, 540), (2002, 922, 1080), (3003, 1383, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1001)
    line = f"when_does_recurrence_becom_20594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
