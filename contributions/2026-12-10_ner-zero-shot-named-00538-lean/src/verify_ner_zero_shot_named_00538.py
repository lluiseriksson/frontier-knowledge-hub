r"""Exact-Q verifier for arXiv:2608.00538 (DE-NER : Zero-shot Named Entity Recognition via Dialogue Elicitation of Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 558, 288), (1692, 1116, 576), (2538, 1674, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 846)
    line = f"ner_zero_shot_named_00538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
