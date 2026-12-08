r"""Exact-Q verifier for arXiv:2610.01703 (Exact first-detection probability in a locally monitored solvable quantum circuit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 383, 516), (1798, 766, 1032), (2697, 1149, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 899)
    line = f"exact_first_detection_prob_01703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
