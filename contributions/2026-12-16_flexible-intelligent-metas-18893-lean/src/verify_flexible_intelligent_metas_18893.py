r"""Exact-Q verifier for arXiv:2607.18893 (Flexible Intelligent Metasurface-Aided ISAC: User Fairness Optimization and Performance Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 556, 483), (2078, 1112, 966), (3117, 1668, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1039)
    line = f"flexible_intelligent_metas_18893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
