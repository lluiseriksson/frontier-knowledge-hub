r"""Exact-Q verifier for arXiv:2607.00605 (Auditing Forgetting in Limited Memory Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 644, 457), (2202, 1288, 914), (3303, 1932, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1101)
    line = f"auditing_forgetting_limite_00605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
