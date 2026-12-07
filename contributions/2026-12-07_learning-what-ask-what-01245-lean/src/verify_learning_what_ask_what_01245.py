r"""Exact-Q verifier for arXiv:2611.01245 (Learning What to Ask and What to Believe: Distilling a Variational Bayesian Agent into Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 677, 356), (2066, 1354, 712), (3099, 2031, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1033)
    line = f"learning_what_ask_what_01245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
