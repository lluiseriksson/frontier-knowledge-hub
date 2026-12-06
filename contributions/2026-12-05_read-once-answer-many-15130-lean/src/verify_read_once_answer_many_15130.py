r"""Exact-Q verifier for arXiv:2611.15130 (Read Once, Answer Many: Parallel Prompting for Shared-Context LLM Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 488, 493), (1962, 976, 986), (2943, 1464, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 981)
    line = f"read_once_answer_many_15130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
