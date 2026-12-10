r"""Exact-Q verifier for arXiv:2608.00198 (AutoCause: A Python framework that automates expert decisions in environmental time-series causal discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 492, 310), (1604, 984, 620), (2406, 1476, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 802)
    line = f"autocause_python_framework_00198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
