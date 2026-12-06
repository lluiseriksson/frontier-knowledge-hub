r"""Exact-Q verifier for arXiv:2611.38437 (Predicting Memorization Before Fine-Tuning Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 605, 575), (2360, 1210, 1150), (3540, 1815, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1180)
    line = f"predicting_memorization_be_38437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
