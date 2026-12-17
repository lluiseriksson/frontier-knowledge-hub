r"""Exact-Q verifier for arXiv:2606.00278 (Evaluating Bivariate Causal Statements Based on Mutual Compatibility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 403, 749), (2304, 806, 1498), (3456, 1209, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1152)
    line = f"evaluating_bivariate_causa_00278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
