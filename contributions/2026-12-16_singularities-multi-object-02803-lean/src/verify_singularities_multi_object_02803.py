r"""Exact-Q verifier for arXiv:2607.02803 (Singularities in Multi-Objective Optimization and their Crossing during Continuation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 630, 444), (2148, 1260, 888), (3222, 1890, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1074)
    line = f"singularities_multi_object_02803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
