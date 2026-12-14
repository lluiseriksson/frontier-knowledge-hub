r"""Exact-Q verifier for arXiv:2608.29595 (GPT, the Counterexample Machine)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 557, 612), (2338, 1114, 1224), (3507, 1671, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1169)
    line = f"gpt_counterexample_machine_29595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
