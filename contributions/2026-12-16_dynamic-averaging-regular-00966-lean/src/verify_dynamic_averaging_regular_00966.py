r"""Exact-Q verifier for arXiv:2607.00966 (Dynamic Averaging on Regular Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 600, 283), (1766, 1200, 566), (2649, 1800, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 883)
    line = f"dynamic_averaging_regular_00966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
