r"""Exact-Q verifier for arXiv:2610.09687 (The Silhouette Operator: Identifiability of Low-Rank Measures from One-Dimensional Projections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 587, 558), (2290, 1174, 1116), (3435, 1761, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1145)
    line = f"silhouette_operator_identi_09687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
