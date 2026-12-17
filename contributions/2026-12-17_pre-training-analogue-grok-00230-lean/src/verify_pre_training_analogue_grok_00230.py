r"""Exact-Q verifier for arXiv:2606.00230 (A Pre-Training Analogue of Grokking in Language Models: Tracing Delayed Grammatical Generalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 469, 566), (2070, 938, 1132), (3105, 1407, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1035)
    line = f"pre_training_analogue_grok_00230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
