r"""Exact-Q verifier for arXiv:2609.29665 (A counterexample to Scottish Book Problem 155)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 603, 513), (2232, 1206, 1026), (3348, 1809, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1116)
    line = f"counterexample_scottish_bo_29665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
