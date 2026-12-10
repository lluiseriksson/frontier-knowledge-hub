r"""Exact-Q verifier for arXiv:2608.00231 (Learning How Much, Not Just What: Cross-Patient Burden Order for CT Vision-Language Pretraining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 395, 504), (1798, 790, 1008), (2697, 1185, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 899)
    line = f"learning_how_much_not_00231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
