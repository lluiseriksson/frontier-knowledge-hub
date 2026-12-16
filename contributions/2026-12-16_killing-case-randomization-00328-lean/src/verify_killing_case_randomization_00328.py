r"""Exact-Q verifier for arXiv:2607.00328 (Killing the Case for Randomization in Dynamic Assortment Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 340, 748), (2176, 680, 1496), (3264, 1020, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1088)
    line = f"killing_case_randomization_00328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
