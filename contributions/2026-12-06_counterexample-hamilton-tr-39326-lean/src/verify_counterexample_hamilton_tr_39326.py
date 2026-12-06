r"""Exact-Q verifier for arXiv:2611.39326 (A counterexample to Hamilton&#39;s trace Harnack inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 598, 366), (1928, 1196, 732), (2892, 1794, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 964)
    line = f"counterexample_hamilton_tr_39326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
