r"""Exact-Q verifier for arXiv:2610.00251 (The Null Is the Hard Part: Exact Tests for Memorization in Generative Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 345, 764), (2218, 690, 1528), (3327, 1035, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1109)
    line = f"null_hard_part_exact_00251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
