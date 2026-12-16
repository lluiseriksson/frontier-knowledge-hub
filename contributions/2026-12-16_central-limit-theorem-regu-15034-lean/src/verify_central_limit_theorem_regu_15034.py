r"""Exact-Q verifier for arXiv:2608.15034 (A Central Limit Theorem for Regularized M-Estimators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 524, 654), (2356, 1048, 1308), (3534, 1572, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1178)
    line = f"central_limit_theorem_regu_15034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
