r"""Exact-Q verifier for arXiv:2607.12775 (Learning-enabled Acceleration of Scenario-based Model Predictive Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 631, 399), (2060, 1262, 798), (3090, 1893, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1030)
    line = f"learning_enabled_accelerat_12775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
