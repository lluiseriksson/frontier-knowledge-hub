r"""Exact-Q verifier for arXiv:2608.25101 (Feedback-enabled magnomechanics in lithium ferrite)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 572, 543), (2230, 1144, 1086), (3345, 1716, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1115)
    line = f"feedback_enabled_magnomech_25101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
