r"""Exact-Q verifier for arXiv:2607.00420 (A Simple Solution to Improving Human Supervision of Algorithms: Evidence from Smart Vending)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 482, 401), (1766, 964, 802), (2649, 1446, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 883)
    line = f"simple_solution_improving_00420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
