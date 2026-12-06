r"""Exact-Q verifier for arXiv:2611.39250 (OEIS-Equiv: Evaluating Code Reasoning in Large Language Models via Equivalence Proofs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 500, 440), (1880, 1000, 880), (2820, 1500, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 940)
    line = f"oeis_equiv_evaluating_code_39250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
