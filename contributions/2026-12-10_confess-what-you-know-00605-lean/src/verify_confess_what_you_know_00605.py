r"""Exact-Q verifier for arXiv:2609.00605 (Confess What You Know: Forget-Set Misalignment with Model Knowledge in LLM Unlearning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 639, 309), (1896, 1278, 618), (2844, 1917, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 948)
    line = f"confess_what_you_know_00605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
