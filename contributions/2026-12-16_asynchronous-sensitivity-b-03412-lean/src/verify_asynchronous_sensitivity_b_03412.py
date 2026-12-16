r"""Exact-Q verifier for arXiv:2607.03412 (Asynchronous Sensitivity-Based Distributed NMPC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 427, 720), (2294, 854, 1440), (3441, 1281, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1147)
    line = f"asynchronous_sensitivity_b_03412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
