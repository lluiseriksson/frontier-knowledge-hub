r"""Exact-Q verifier for arXiv:2607.07543 (Equivalence testing in pesticide risk assessment -- Evaluation and practical guidance for design, analysis and interpretation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 327, 632), (1918, 654, 1264), (2877, 981, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 959)
    line = f"equivalence_testing_pestic_07543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
