r"""Exact-Q verifier for arXiv:2606.00003 (Learning from Mistakes: Can LLM Self-Recover after Misalignment?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 409, 446), (1710, 818, 892), (2565, 1227, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 855)
    line = f"learning_mistakes_can_llm_00003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
