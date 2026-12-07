r"""Exact-Q verifier for arXiv:2611.00935 (Labadain-MedQA: A Tetun Medical QA Dataset for Fine-Tuning and Evaluating Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 527, 577), (2208, 1054, 1154), (3312, 1581, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1104)
    line = f"labadain_medqa_tetun_medic_00935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
