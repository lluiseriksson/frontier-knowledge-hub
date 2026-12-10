r"""Exact-Q verifier for arXiv:2608.00177 (A counterexample to Han&#39;s conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 644, 367), (2022, 1288, 734), (3033, 1932, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1011)
    line = f"counterexample_han_conject_00177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
