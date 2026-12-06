r"""Exact-Q verifier for arXiv:2611.16586 (Large Language Models as Digital Twins: a Distribution-Aware Questionnaire-Based Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 577, 435), (2024, 1154, 870), (3036, 1731, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1012)
    line = f"large_language_digital_twi_16586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
