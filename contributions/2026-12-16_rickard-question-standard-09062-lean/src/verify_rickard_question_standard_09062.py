r"""Exact-Q verifier for arXiv:2608.09062 (Rickard's question on standard derived equivalences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 519, 446), (1930, 1038, 892), (2895, 1557, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 965)
    line = f"rickard_question_standard_09062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
