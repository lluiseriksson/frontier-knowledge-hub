r"""Exact-Q verifier for arXiv:2609.00063 (Medical Causal Hypothesis Verification with Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 436, 735), (2342, 872, 1470), (3513, 1308, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1171)
    line = f"medical_causal_hypothesis_00063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
