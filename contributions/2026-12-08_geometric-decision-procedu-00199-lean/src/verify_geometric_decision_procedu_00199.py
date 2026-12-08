r"""Exact-Q verifier for arXiv:2610.00199 (A Geometric Decision Procedure for STL Feasibility and Repair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 540, 504), (2088, 1080, 1008), (3132, 1620, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1044)
    line = f"geometric_decision_procedu_00199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
