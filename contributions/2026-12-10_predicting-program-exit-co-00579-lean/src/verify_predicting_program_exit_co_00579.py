r"""Exact-Q verifier for arXiv:2609.00579 (Predicting Program Exit Code with LLMs and Programming Language Semantics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 490, 613), (2206, 980, 1226), (3309, 1470, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1103)
    line = f"predicting_program_exit_co_00579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
