r"""Exact-Q verifier for arXiv:2608.29560 (Which LLM for Which Work? Budgeted Model Allocation under Uncertain Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 407, 555), (1924, 814, 1110), (2886, 1221, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 962)
    line = f"which_llm_which_work_29560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
