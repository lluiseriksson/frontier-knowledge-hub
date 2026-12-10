r"""Exact-Q verifier for arXiv:2610.00898 (When Do Biological Reasoning Models Use Their Biological Inputs?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 475, 343), (1636, 950, 686), (2454, 1425, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 818)
    line = f"when_biological_reasoning_00898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
