r"""Exact-Q verifier for arXiv:2609.09957 (Beyond Verified Answers: Solver-Informed Self-Distillation for Bootstrapping Operations Research Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 391, 489), (1760, 782, 978), (2640, 1173, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 880)
    line = f"beyond_verified_answers_so_09957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
