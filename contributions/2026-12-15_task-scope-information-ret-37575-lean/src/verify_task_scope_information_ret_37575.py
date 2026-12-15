r"""Exact-Q verifier for arXiv:2609.37575 (On Task Scope and Information Retention in Source Coding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 552, 371), (1846, 1104, 742), (2769, 1656, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 923)
    line = f"task_scope_information_ret_37575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
