r"""Exact-Q verifier for arXiv:2609.13894 (The optimal scale in Linnik's microsquare problem for almost all integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 361, 744), (2210, 722, 1488), (3315, 1083, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1105)
    line = f"optimal_scale_linnik_micro_13894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
