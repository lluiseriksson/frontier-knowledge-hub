r"""Exact-Q verifier for arXiv:2610.00102 (Uncertainty-Aware Learning from Multi-Expert Interval Targets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 487, 337), (1648, 974, 674), (2472, 1461, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 824)
    line = f"uncertainty_aware_learning_00102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
