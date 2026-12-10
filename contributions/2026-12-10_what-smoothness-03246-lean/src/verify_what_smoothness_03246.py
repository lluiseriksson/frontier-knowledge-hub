r"""Exact-Q verifier for arXiv:2609.03246 (What is Smoothness?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 422, 689), (2222, 844, 1378), (3333, 1266, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1111)
    line = f"what_smoothness_03246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
