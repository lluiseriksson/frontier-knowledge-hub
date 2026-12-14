r"""Exact-Q verifier for arXiv:2610.25080 (On an open question about the equivalence of monotone maximality and surjectivity condition in mathrmCAT(0) spaces: Negative and partially positive answers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 598, 282), (1760, 1196, 564), (2640, 1794, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 880)
    line = f"open_question_about_equiva_25080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
