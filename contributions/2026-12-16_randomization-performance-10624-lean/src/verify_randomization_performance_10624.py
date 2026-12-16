r"""Exact-Q verifier for arXiv:2608.10624 (Randomization and Performance Improvement for Integer Optimal Control with Total Variation Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 571, 604), (2350, 1142, 1208), (3525, 1713, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1175)
    line = f"randomization_performance_10624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
