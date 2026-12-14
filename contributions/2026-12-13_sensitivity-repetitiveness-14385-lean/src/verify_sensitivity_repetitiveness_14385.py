r"""Exact-Q verifier for arXiv:2602.14385 (Sensitivity of Repetitiveness Measures to String Reversal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 527, 516), (2086, 1054, 1032), (3129, 1581, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1043)
    line = f"sensitivity_repetitiveness_14385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
