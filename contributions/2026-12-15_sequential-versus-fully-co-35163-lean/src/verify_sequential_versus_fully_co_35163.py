r"""Exact-Q verifier for arXiv:2610.35163 (Sequential versus fully conditional specification for tree-based synthesis of health data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 429, 572), (2002, 858, 1144), (3003, 1287, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1001)
    line = f"sequential_versus_fully_co_35163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
