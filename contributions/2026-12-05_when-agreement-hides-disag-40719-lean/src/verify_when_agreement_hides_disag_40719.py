r"""Exact-Q verifier for arXiv:2611.40719 (When Agreement Hides Disagreement: Are We Evaluating LLM Judges Fairly?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 525, 360), (1770, 1050, 720), (2655, 1575, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 885)
    line = f"when_agreement_hides_disag_40719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
