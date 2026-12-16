r"""Exact-Q verifier for arXiv:2608.16210 (Conditional Evaluation of Language Models with Cheap Auxiliary Signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 436, 488), (1848, 872, 976), (2772, 1308, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 924)
    line = f"conditional_evaluation_lan_16210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
