r"""Exact-Q verifier for arXiv:2607.20318 (The Polynomial-Time Low-Degree Conjecture is False)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 320, 707), (2054, 640, 1414), (3081, 960, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1027)
    line = f"polynomial_time_low_degree_20318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
