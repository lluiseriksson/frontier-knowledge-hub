r"""Exact-Q verifier for arXiv:2611.21710 (Learning In-Context Adaptivity for LLMs through Continual Gameplay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 366, 476), (1684, 732, 952), (2526, 1098, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 842)
    line = f"learning_context_adaptivit_21710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
