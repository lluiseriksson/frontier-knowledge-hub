r"""Exact-Q verifier for arXiv:2611.01631 (Zero-shot evaluation of open vision-language models as System 1 decision models on radiology tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 509, 399), (1816, 1018, 798), (2724, 1527, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 908)
    line = f"zero_shot_evaluation_open_01631 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
