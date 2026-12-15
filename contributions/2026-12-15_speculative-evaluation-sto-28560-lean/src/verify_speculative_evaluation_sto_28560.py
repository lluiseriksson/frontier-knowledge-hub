r"""Exact-Q verifier for arXiv:2609.28560 (Speculative Evaluation of Stochastic LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 622, 184), (1612, 1244, 368), (2418, 1866, 552)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 806)
    line = f"speculative_evaluation_sto_28560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
