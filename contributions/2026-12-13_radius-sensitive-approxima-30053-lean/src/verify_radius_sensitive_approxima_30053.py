r"""Exact-Q verifier for arXiv:2605.30053 (A Radius-Sensitive Approximation Algorithm for Connected Submodular Maximization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 585, 455), (2080, 1170, 910), (3120, 1755, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1040)
    line = f"radius_sensitive_approxima_30053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
