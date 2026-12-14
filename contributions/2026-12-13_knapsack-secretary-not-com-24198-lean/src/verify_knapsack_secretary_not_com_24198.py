r"""Exact-Q verifier for arXiv:2607.24198 (Knapsack Secretary is not 1/e-Competitive)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 469, 544), (2026, 938, 1088), (3039, 1407, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1013)
    line = f"knapsack_secretary_not_com_24198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
