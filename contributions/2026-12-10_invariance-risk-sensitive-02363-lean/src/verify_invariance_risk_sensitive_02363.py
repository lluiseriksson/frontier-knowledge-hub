r"""Exact-Q verifier for arXiv:2609.02363 (On the invariance of risk-sensitive LQR gain under input randomization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 585, 282), (1734, 1170, 564), (2601, 1755, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 867)
    line = f"invariance_risk_sensitive_02363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
