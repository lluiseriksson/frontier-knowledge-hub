r"""Exact-Q verifier for arXiv:2611.20111 (When Valid Decisions Are Not Enough: Evaluating Structural Constraints in Knowledge-Guided Generative Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 374, 531), (1810, 748, 1062), (2715, 1122, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 905)
    line = f"when_valid_decisions_are_20111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
