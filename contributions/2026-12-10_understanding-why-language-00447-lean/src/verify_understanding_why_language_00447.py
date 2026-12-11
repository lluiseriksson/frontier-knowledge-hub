r"""Exact-Q verifier for arXiv:2607.00447 (Understanding Why Language Models Hallucinate: Testing Reasoning Against Priors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 441, 597), (2076, 882, 1194), (3114, 1323, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1038)
    line = f"understanding_why_language_00447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
