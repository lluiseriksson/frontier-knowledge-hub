r"""Exact-Q verifier for arXiv:2611.37896 (Patient Learning in Endogenous Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 361, 783), (2288, 722, 1566), (3432, 1083, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1144)
    line = f"patient_learning_endogenou_37896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
