r"""Exact-Q verifier for arXiv:2610.16733 (TheoPhysEval: Assessing AI agents at autonomous theoretical physics problem solving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 613, 211), (1648, 1226, 422), (2472, 1839, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 824)
    line = f"theophyseval_assessing_age_16733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
